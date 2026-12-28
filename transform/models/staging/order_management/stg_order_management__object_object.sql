select
    source_object_id,
    target_object_id,
    qualifier

from {{ source('order_management', 'object_object') }}