-- SCD2 snapshot of the golden customer record.
-- Timestamp strategy on the ingestion watermark: every attribute change
-- opens a new history row. Gold consumers needing "customer as of date"
-- join on the valid period instead of assuming current values.
{% snapshot customers_snapshot %}

{{ config(
    unique_key="customer_id",
    strategy="timestamp",
    updated_at="_loaded_at",
    target_schema="snapshots",
    tags=["gold"]
) }}

select * from {{ ref('stg_customers') }}

{% endsnapshot %}
