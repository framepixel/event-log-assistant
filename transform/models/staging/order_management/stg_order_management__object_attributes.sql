select
    object_id,
    attribute_name,
    attribute_value,
    convert_timezone('UTC', attribute_time::timestamp_tz)::timestamp_ntz as attribute_time

from {{ source('order_management', 'object_attributes') }}