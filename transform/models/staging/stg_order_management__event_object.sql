select 
    event_id,
    object_id,
    qualifier

from {{ source('order_management', 'event_object') }}