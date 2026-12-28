#!/usr/bin/env python3
"""
Quality gate — the publish-time enforcement of the data quality policy.

Pipeline position:

    dbt build ──► quality_gate.py ──PASS──► publish gold / open dashboards
                            │
                            └──FAIL──► gold held at last-good · alert domain pod

Rule catalogs are declarative (rules/quality-rules.yaml). Each dataset has a
quality tier (P1/P2/P3) and an SLO; a dataset that misses its SLO fails the
gate. This is "trust as code": quality stops being a slide and becomes a merge
gate. No human heroics required at 2 a.m.

Usage:
    pip install pyyaml                     # once (JSON rules files work with zero deps)
    python quality_gate.py --rules rules/quality-rules.yaml --demo
    python quality_gate.py --rules rules/quality-rules.yaml --demo --clean
    python quality_gate.py --rules rules/quality-rules.yaml --db warehouse.db

To point at a real warehouse: swap `run_sql` for your client (BigQuery,
Snowflake, Databricks, …). Everything else is warehouse-agnostic.

Exit codes:  0 = all SLOs met · 1 = SLO breach (build held) · 2 = config error
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sqlite3
import sys
from dataclasses import dataclass
from pathlib import Path


# --------------------------------------------------------------------------
# Catalog loading (YAML preferred, JSON supported for zero-dependency runs)
# --------------------------------------------------------------------------

def load_catalog(path: str) -> dict:
    text = Path(path).read_text()
    if path.lower().endswith(".json"):
        return json.loads(text)
    try:
        import yaml  # type: ignore
    except ImportError:
        sys.exit("pyyaml is required for YAML rule catalogs:  pip install pyyaml")
    return yaml.safe_load(text)


def sql_lit(value) -> str:
    if isinstance(value, str):
        return "'" + value.replace("'", "''") + "'"
    return str(value)


# --------------------------------------------------------------------------
# Rule → SQL translation
# --------------------------------------------------------------------------

def rule_where(rule: dict) -> str | None:
    """Return a WHERE clause that selects BAD rows, or None for special rules."""
    t = rule.get("type")
    col = rule.get("column", "")
    if t == "not_null":
        return f"{col} is null"
    if t == "positive":
        return f"{col} is null or {col} <= 0"
    if t == "range":
        parts = []
        if "min" in rule:
            parts.append(f"{col} < {sql_lit(rule['min'])}")
        if "max" in rule:
            parts.append(f"{col} > {sql_lit(rule['max'])}")
        return " or ".join(parts) or "1=0"
    if t == "accepted_values":
        vals = ", ".join(sql_lit(v) for v in rule.get("values", []))
        return f"{col} is null or {col} not in ({vals})"
    if t == "expression":
        return rule.get("expression", "1=0")
    return None


def run_sql(conn, sql: str):
    """Single adapter seam. Swap for your warehouse client in production."""
    cur = conn.execute(sql)
    return cur.fetchone()


def eval_rule(conn, table: str, rule: dict, n_rows: int) -> tuple[int, bool]:
    """Return (bad_rows, ok) for one rule."""
    if rule.get("type") == "unique":
        col = rule["column"]
        (bad,) = run_sql(conn, f"select count(*) - count(distinct {col}) from {table}")
        return bad, bad == 0
    where = rule_where(rule)
    if where is None:
        return 0, True
    (bad,) = run_sql(conn, f"select count(*) from {table} where {where}")
    return bad, bad == 0


def check_freshness(conn, table: str, rule: dict, sla: dict) -> bool:
    col = rule.get("column", sla.get("freshness_column", "_loaded_at"))
    hours = int(sla.get("max_staleness_hours", 26))
    # sqlite time arithmetic; a warehouse adapter would translate to its own.
    (bad,) = run_sql(conn,
                     f"select count(*) from {table} where {col} < datetime('now', '-{hours} hours')")
    return bad == 0


# --------------------------------------------------------------------------
# Demo data (synthetic; defects are planted so you can watch the gate work)
# --------------------------------------------------------------------------

def seed_demo(conn, plant: bool) -> None:
    c = conn.cursor()
    c.executescript("""
        drop table if exists customers;
        create table customers (customer_id integer, first_name text, last_name text,
                                email text, segment text, region text,
                                customer_since date, _loaded_at text);
        drop table if exists orders;
        create table orders (order_id integer, customer_id integer, order_date date,
                             status text, gross_amount real, discount_amount real,
                             net_amount real, _loaded_at text);
        drop table if exists order_items;
        create table order_items (order_id integer, product_id integer,
                                  quantity integer, unit_price real);
        drop table if exists products;
        create table products (product_id integer, product_name text, category text,
                               unit_price real, is_active boolean);
        drop table if exists monthly_revenue;
        create table monthly_revenue (month text, product_category text, region text,
                                      customer_segment text, gross_revenue real,
                                      net_revenue real, order_count integer,
                                      unique_customers integer);
    """)
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    segments = ["enterprise", "midmarket", "smb"]
    regions = ["na", "emea", "apac"]

    for i in range(1, 101):
        c.execute("insert into customers values (?,?,?,?,?,?,?,?)",
                  (i, f"First{i}", f"Last{i}", f"user{i}@example.com",
                   segments[i % 3], regions[i % 3], "2023-05-01", now))

    for i in range(1001, 1121):
        gross = 1000 + (i % 700)
        disc = 0 if i % 5 else 100
        c.execute("insert into orders values (?,?,?,?,?,?,?,?)",
                  (i, 1 + (i % 100), "2026-01-15", "completed",
                   gross, disc, gross - disc, now))

    for i in range(1, 151):
        c.execute("insert into order_items values (?,?,?,?)",
                  (1001 + (i % 120), 1 + (i % 40), 1 + (i % 3), 50 + (i % 30) * 10))

    for i in range(1, 41):
        c.execute("insert into products values (?,?,?,?,?)",
                  (i, f"Product {i}", "software" if i % 2 else "services",
                   100 + i * 10, 1))

    for m in range(1, 13):
        for k, cat in enumerate(["software", "services"]):
            gross = 4000 + m * 300 + k * 900
            c.execute("insert into monthly_revenue values (?,?,?,?,?,?,?,?)",
                      (f"2025-{m:02d}-01", cat, "na", "enterprise",
                       gross, gross * 0.85, 5 + m, 3 + m))

    if plant:
        # Deliberate defects — the gate must catch all of these:
        c.execute("update customers set email = null where customer_id = 7")
        c.execute("insert into customers values (7,'Dup','Row','dup7@example.com','smb','na','2023-01-01',?)", (now,))
        c.execute("update orders set status = 'pending' where order_id = 1005")
        c.execute("update orders set net_amount = -500 where order_id = 1009")
        c.execute("update order_items set quantity = -1 where order_id = 1001")
        c.execute("update order_items set unit_price = 0 where order_id = 1002")
        c.execute("update monthly_revenue set net_revenue = -1200 "
                  "where month = '2025-09-01' and product_category = 'software'")
        c.execute("update monthly_revenue set net_revenue = null "
                  "where month = '2025-08-01' and product_category = 'services'")
    conn.commit()


# --------------------------------------------------------------------------
# Gate
# --------------------------------------------------------------------------

@dataclass
class DatasetResult:
    dataset: str
    tier: str
    n_rows: int
    score: float
    slo: float
    fresh_ok: bool
    failures: list[str]

    @property
    def passes(self) -> bool:
        return self.score >= self.slo and self.fresh_ok


def eval_dataset(conn, ds: dict) -> DatasetResult:
    table = ds["table"]
    sla = ds.get("sla", {})
    (n_rows,) = run_sql(conn, f"select count(*) from {table}")

    failures: list[str] = []
    rates = []
    fresh_ok = True
    for rule in ds.get("rules", []):
        if rule.get("type") == "freshness":
            fresh_ok = check_freshness(conn, table, rule, sla)
            if not fresh_ok:
                failures.append(f"{rule['id']} (stale > {sla.get('max_staleness_hours', 26)}h)")
            continue
        bad, ok = eval_rule(conn, table, rule, n_rows)
        rates.append(1.0 - (bad / n_rows if n_rows else 0.0))
        if not ok:
            failures.append(f"{rule['id']} ({bad} bad rows / {n_rows})")

    score = sum(rates) / len(rates) if rates else 1.0
    return DatasetResult(
        dataset=ds["id"], tier=ds.get("tier", "P3"), n_rows=n_rows,
        score=score, slo=sla.get("min_pass_rate", 1.0),
        fresh_ok=fresh_ok, failures=failures)


def main() -> int:
    ap = argparse.ArgumentParser(description="Quality gate for the data estate")
    ap.add_argument("--rules", required=True, help="Path to the rule catalog (YAML or JSON)")
    ap.add_argument("--db", help="SQLite database file (default: in-memory demo)")
    ap.add_argument("--demo", action="store_true", help="Seed synthetic demo data")
    ap.add_argument("--clean", action="store_true", help="Demo without planted defects")
    args = ap.parse_args()

    catalog = load_catalog(args.rules)
    datasets = catalog.get("datasets", [])
    if not datasets:
        print("config error: no datasets in rule catalog", file=sys.stderr)
        return 2

    conn = sqlite3.connect(":memory:" if args.demo else args.db)
    if args.demo:
        seed_demo(conn, plant=not args.clean)
    elif not args.db:
        print("config error: pass --db <file> or --demo", file=sys.stderr)
        return 2

    print(f"QUALITY GATE — {dt.date.today().isoformat()}  "
          f"(mode: {'demo' + ('-clean' if args.clean else '-with-planted-defects') if args.demo else args.db})")
    print("-" * 100)
    header = f"{'DATASET':<24} {'TIER':<5} {'ROWS':>7} {'SCORE':>8} {'SLO':>8} {'FRESH':>6}  RESULT"
    print(header)
    print("-" * 100)

    results = [eval_dataset(conn, ds) for ds in datasets]
    for r in results:
        verdict = "PASS" if r.passes else "** FAIL **"
        fresh = "ok" if r.fresh_ok else "STALE"
        print(f"{r.dataset:<24} {r.tier:<5} {r.n_rows:>7} "
              f"{r.score * 100:>7.1f}% {r.slo * 100:>7.0f}% {fresh:>6}  {verdict}")

    print("-" * 100)
    failed = [r for r in results if not r.passes]
    for r in failed:
        print(f"\n  {r.dataset} ({r.tier}) missed its SLO:")
        for f in r.failures:
            print(f"    ✗ {f}")

    n = len(results)
    if failed:
        print(f"\nGATE FAILED — {len(failed)}/{n} datasets below SLO. "
              f"Gold held at last-known-good; owning pod notified (L1 clock starts).")
        return 1
    print(f"\nGATE PASSED — {n}/{n} datasets meet their SLOs. Gold published.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
