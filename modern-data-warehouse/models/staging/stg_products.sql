-- SILVER: normalize the product catalog.
with source as (

    select * from {{ source('erp', 'products') }}

),

renamed as (

    select
        cast(product_id as string)                       as product_id,
        initcap(trim(name))                              as product_name,
        coalesce(nullif(trim(category), ''), 'unclassified') as category,
        unit_price                                       as unit_price,
        coalesce(is_active, true)                        as is_active

    from source

)

select * from renamed
