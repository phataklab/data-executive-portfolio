-- SILVER: normalize CRM customer records.
-- Conventions: cast/trim/case at the edge, null-safe, one row per source row.
with source as (

    select * from {{ source('crm', 'customers') }}

),

renamed as (

    select
        -- identity
        cast(customer_id as string)                     as customer_id,

        -- attributes, normalized
        initcap(trim(first_name))                       as first_name,
        initcap(trim(last_name))                        as last_name,
        nullif(lower(trim(email)), '')                  as email,
        coalesce(nullif(trim(segment), ''), 'unknown')  as segment,
        coalesce(nullif(trim(region), ''), 'unknown')   as region,

        -- time
        cast(customer_since as date)                    as customer_since,

        -- provenance (used by the SCD2 snapshot)
        _loaded_at

    from source

)

select * from renamed
