{# Custom test: a measure column must be strictly positive. #}
{% test positive_value(model, column_name) %}

  select count(*) as failing_rows
  from {{ model }}
  where {{ column_name }} <= 0

{% endtest %}
