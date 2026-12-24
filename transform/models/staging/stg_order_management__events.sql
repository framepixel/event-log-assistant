select
    event_id,
    event_type,
    convert_timezone('UTC', event_time::timestamp_tz)::timestamp_ntz as event_time

from {{ source('order_management', 'events') }}