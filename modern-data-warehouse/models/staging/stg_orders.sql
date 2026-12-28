-- SILVER: normalize order headers.
with source as (

    select * from {{ source('erp', 'orders') }}

),

renamed as (

    select
        cast(order_id as string)                        as order_id,
        cast(customer_id as string)                     as customer_id,
        cast(order_date as date)                        as order_date,
        lower(trim(status))                             as status,

        -- money: keep source precision, derive the number governance defines
        gross_amount                                    as gross_amount,
        coalesce(discount_amount, 0)                    as discount_amount,
        gross_amount - coalesce(discount_amount, 0)     as net_amount,

        _loaded_at

    from source

)

select * from renamed
