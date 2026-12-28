-- Classic star schema for relational consumers (or as a design reference for the gold layer).
-- In the dbt project the equivalent is the mart_* models; this DDL documents
-- the dimensional contracts some legacy consumers still expect.

create schema if not exists star;

create table star.dim_customer (
    customer_key     bigint generated always as identity,
    customer_id      string  not null unique,   -- natural key from the golden record
    customer_name    string,
    segment          string,                    -- enterprise | midmarket | smb
    region           string,
    customer_since   date,
    valid_from       date    not null,
    valid_to         date,                      -- null = current
    primary key (customer_key, valid_from)
);

create table star.dim_product (
    product_key      bigint generated always as identity,
    product_id       string  not null unique,
    product_name     string,
    category         string,
    unit_price       numeric(12, 2),
    is_active        boolean,
    primary key (product_key)
);

create table star.dim_date (
    date_key         date    primary key,
    calendar_month   date,
    fiscal_month     date,
    calendar_year    int,
    quarter          string
);

create table star.fact_sales (
    sales_key        bigint generated always as identity,
    order_id         string   not null,
    order_date       date     not null references star.dim_date(date_key),
    customer_key     bigint   references star.dim_customer(customer_key),
    product_key      bigint   references star.dim_product(product_key),
    quantity         int,
    line_gross       numeric(12, 2),
    line_net         numeric(12, 2),
    primary key (sales_key)
);

-- The only join contract analysts should use: golden keys + conformed dims.
-- (Enforced in reviews: no fact joins to source tables directly.)
