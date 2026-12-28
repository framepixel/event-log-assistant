select
    object_id,
    object_type

from {{ source('order_management', 'objects') }}