-- GOLD: cohort retention on the golden customer record.
-- A customer's cohort = first month of a completed order.
with lines as (

    select * from {{ ref('int_order_lines') }}

),

activity as (

    select
        customer_id,
        date_trunc('month', order_date) as active_month
    from lines
    group by 1, 2

),

cohorts as (

    select
        customer_id,
        min(active_month) as cohort_month
    from activity
    group by 1

)

select
    c.cohort_month,
    a.active_month,
    ( extract(year from a.active_month) * 12 + extract(month from a.active_month)
    - (extract(year from c.cohort_month) * 12 + extract(month from c.cohort_month) ) as months_since,
    count(distinct a.customer_id) as active_customers

from activity a
join cohorts c on a.customer_id = c.customer_id
group by 1, 2, 3
