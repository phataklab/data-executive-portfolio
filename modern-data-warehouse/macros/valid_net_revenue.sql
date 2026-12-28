{# Custom test: money in the gold layer must never be negative. #}
{% test valid_net_revenue(model, column_name) %}

  select count(*) as failing_rows
  from {{ model }}
  where {{ column_name }} < 0

{% endtest %}
