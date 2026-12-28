-- SILVER: normalize order line items.
with source as (

    select * from {{ source('erp', 'order_items') }}

),

renamed as (

    select
        cast(order_id as string)     as order_id,
        cast(product_id as string)   as product_id,
        cast(quantity as int)        as quantity,
        unit_price                   as unit_price,
        quantity * unit_price        as line_gross

    from source

)

select * from renamed
