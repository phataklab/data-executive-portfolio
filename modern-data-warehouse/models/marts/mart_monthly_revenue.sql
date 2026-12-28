-- GOLD: the board's revenue number.
-- Definition (glossary v2): Net Revenue = completed orders, after contractual discounts.
-- Published only when the CI quality gate passes (P1 dataset).
with lines as (

    select * from {{ ref('int_order_lines') }}

)

select
    date_trunc('month', order_date)              as month,
    coalesce(product_category, 'unclassified')   as product_category,
    coalesce(region, 'unknown')                  as region,
    coalesce(customer_segment, 'unknown')        as customer_segment,

    sum(line_gross)                             as gross_revenue,
    sum(line_net)                               as net_revenue,
    count(distinct order_id)                    as order_count,
    count(distinct customer_id)                 as unique_customers,
    sum(line_net) / nullif(count(distinct order_id), 0)  as avg_order_value

from lines
group by 1, 2, 3, 4
