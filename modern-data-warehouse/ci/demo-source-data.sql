-- Demo source data for local runs and CI (.github/workflows/dbt-ci.yml).
-- Realistic-ish synthetic data: 6 customers, 4 products, 12 orders over ~12 months.

create schema if not exists crm;
create schema if not exists erp;

drop table if exists crm.customers;
create table crm.customers (
    customer_id    int,
    first_name     text,
    last_name      text,
    email          text,
    segment        text,
    region         text,
    customer_since date,
    _loaded_at     timestamptz default now()
);

insert into crm.customers
(customer_id, first_name, last_name, email, segment, region, customer_since) values
(1, 'Ada',       'Lovelace', 'ADA@ANALYTICAL.COM',  'enterprise', 'na',   date '2022-03-12'),
(2, 'Grace',     'Hopper',   'GRACE@COMPILER.IO',   'smb',        'emea', date '2022-06-02'),
(3, 'Alan',      'Turing',   'ALAN@MACHINES.AI',    'enterprise', 'na',   date '2022-09-15'),
(4, 'Katherine', 'Johnson',  'KATHERINE@ORBITS.COM','midmarket',  'apac', date '2023-01-20'),
(5, 'Marie',     'Curie',    'MARIE@RADLAB.COM',    'smb',        'na',   date '2023-04-08'),
(6, 'Dennis',    'Ritchie',  'DENNIS@KERNELS.DEV',  'midmarket',  'emea', date '2023-08-25');

drop table if exists erp.products;
create table erp.products (
    product_id  int,
    name        text,
    category    text,
    unit_price  numeric(12, 2),
    is_active   boolean
);

insert into erp.products values
(1, 'Atlas CRM',        'software', 4500, true),
(2, 'Fusion BI',        'software', 3200, true),
(3, 'DataVault Pro',    'software', 8800, true),
(4, 'Support Plan Gold','services', 1500, true);

drop table if exists erp.orders;
create table erp.orders (
    order_id         int,
    customer_id      int,
    order_date       date,
    status           text,
    gross_amount     numeric(12, 2),
    discount_amount  numeric(12, 2),
    _loaded_at       timestamptz default now()
);

insert into erp.orders values
(101, 1, date '2025-09-01', 'completed', 4500,    0),
(102, 1, date '2025-12-15', 'completed', 4500,  450),
(103, 2, date '2026-01-10', 'completed', 3200,  320),
(104, 3, date '2025-10-05', 'completed', 8800,  880),
(105, 3, date '2026-02-20', 'completed', 8800,    0),
(106, 4, date '2026-03-03', 'completed', 4500,    0),
(107, 5, date '2026-04-11', 'completed', 1500,    0),
(108, 2, date '2026-05-19', 'cancelled', 3200,  320),
(109, 4, date '2026-06-07', 'completed', 1500,  150),
(110, 6, date '2026-07-14', 'completed', 8800,  880),
(111, 1, date '2026-08-22', 'completed', 4500,  450),
(112, 5, date '2026-09-30', 'completed', 3200,    0);

drop table if exists erp.order_items;
create table erp.order_items (
    order_id    int,
    product_id  int,
    quantity    int,
    unit_price  numeric(12, 2)
);

insert into erp.order_items values
(101, 1, 1, 4500), (102, 1, 1, 4500), (103, 2, 1, 3200),
(104, 3, 1, 8800), (105, 3, 1, 8800), (106, 1, 1, 4500),
(107, 4, 1, 1500), (108, 2, 1, 3200), (109, 4, 1, 1500),
(110, 3, 1, 8800), (111, 1, 1, 4500), (112, 2, 1, 3200);
