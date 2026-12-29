with offer_events as (

    select
        objects.object_id as offer_id,
        max(events.offered_amount) as offered_amount,
        max(events.monthly_cost) as monthly_cost,
        max(events.number_of_terms) as number_of_terms,
        max(events.first_withdrawal_amount) as first_withdrawal_amount,
        max(events.credit_score) as credit_score,
        min(case when events.event_type = 'O_Create Offer' then events.event_time end) as created_at,
        min(case when events.event_type = 'O_Sent (mail and online)' or events.event_type = 'O_Sent (online only)' then events.event_time end) as sent_at,
        min(case when events.event_type = 'O_Returned' then events.event_time end) as returned_at,
        min(case when events.event_type = 'O_Accepted' then events.event_time end) as accepted_at,
        min(case when events.event_type = 'O_Refused' then events.event_time end) as refused_at,
        min(case when events.event_type = 'O_Cancelled' then events.event_time end) as cancelled_at

    from {{ ref('stg_bpic2017__objects') }} as objects
    inner join {{ ref('stg_bpic2017__event_object') }} as event_object using (object_id)
    inner join {{ ref('stg_bpic2017__events') }} as events using (event_id)
    where objects.object_type = 'Offer'
    group by 1
),

application_offers as (

    select
        source_object_id as application_id,
        target_object_id as offer_id

    from {{ ref('stg_bpic2017__object_object') }}
    where qualifier = 'offer'
),

final as (
    select 
        offer_events.offer_id,
        application_offers.application_id,
        offer_events.offered_amount,
        offer_events.monthly_cost,
        offer_events.number_of_terms,
        offer_events.first_withdrawal_amount,
        offer_events.credit_score,
        offer_events.created_at,
        offer_events.sent_at,
        offer_events.returned_at,
        offer_events.accepted_at,
        offer_events.refused_at,
        offer_events.cancelled_at,
        case when offer_events.accepted_at is not null then 'accepted'
            when offer_events.refused_at is not null then 'refused'
            when offer_events.cancelled_at is not null then 'cancelled'
        else 'open' end as outcome

    from offer_events
    left join application_offers using (offer_id)

)

select * from final