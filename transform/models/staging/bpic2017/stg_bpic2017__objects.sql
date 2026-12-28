select
    object_id,
    object_type

from {{ source('bpic2017', 'objects') }}