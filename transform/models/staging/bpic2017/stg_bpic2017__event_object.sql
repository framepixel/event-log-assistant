select 
    event_id,
    object_id,
    qualifier

from {{ source('bpic2017', 'event_object') }}