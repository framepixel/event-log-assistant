select
    source_object_id,
    target_object_id,
    qualifier

from {{ source('bpic2017', 'object_object') }}