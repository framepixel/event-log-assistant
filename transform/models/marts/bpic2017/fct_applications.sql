with application_events as (
    
    select
        objects.object_id as application_id,
        max(events.application_type) as application_type,
        max(events.loan_goal) as loan_goal,
        max(events.requested_amount) as requested_amount,
        min(case when events.event_type = 'A_Create Application' then events.event_time end) as created_at,
        min(case when events.event_type = 'A_Pending' then events.event_time end) as pending_at,
        min(case when events.event_type = 'A_Denied' then events.event_time end) as denied_at,
        min(case when events.event_type = 'A_Cancelled' then events.event_time end) as cancelled_at,
        count(case when events.event_type = 'A_Incomplete' then 1 end) as incomplete_count

    from {{ ref('stg_bpic2017__objects') }} as objects
    inner join {{ ref('stg_bpic2017__event_object') }} as event_object using (object_id)
    inner join {{ ref('stg_bpic2017__events') }} as events using (event_id)
    where objects.object_type = 'Application'
    group by 1

),

application_offers as (

    select
        source_object_id as application_id,
        count(*) as offer_count

    from {{ ref('stg_bpic2017__object_object') }}
    where qualifier = 'offer'
    group by 1
),

final as (
    select 
        application_events.application_id,
        application_events.application_type,
        application_events.loan_goal,
        application_events.requested_amount,
        application_events.created_at,
        application_events.pending_at,
        application_events.denied_at,
        application_events.cancelled_at,
        application_events.incomplete_count,
        application_offers.offer_count,
        case when application_events.pending_at is not null then 'approved'
            when application_events.denied_at is not null then 'denied'
            when application_events.cancelled_at is not null then 'cancelled'
        else 'open' end as outcome

    from application_events
    left join application_offers using (application_id)

)

select * from final