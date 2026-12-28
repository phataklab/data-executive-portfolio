-- INTERMEDIATE: conformed, line-level fact.
-- Implementation detail (materialized as a CTE): joins orders × items × product × golden customer,
-- allocates the header discount proportionally across lines, and drops cancelled orders.
with orders as (

    select * from {{ ref('stg_orders') }}

),

items as (

    select * from {{ ref('stg_order_items') }}

),

products as (

    select * from {{ ref('stg_products') }}

),

customers as (

    select * from {{ ref('stg_customers') }}

),

enriched as (

    select
        o.order_id,
        o.order_date,
        o.status,

        c.customer_id,
        c.segment                                   as customer_segment,
        c.region,

        i.product_id,
        p.category                                  as product_category,

        i.line_gross,
        i.line_gross
            * (o.net_amount / nullif(o.gross_amount, 0))  as line_net

    from orders o
    join items i          on o.order_id  = i.order_id
    left join products p  on i.product_id = p.product_id
    left join customers c on o.customer_id = c.customer_id

    where o.status = 'completed'      -- revenue recognition: completed only

)

select * from enriched
