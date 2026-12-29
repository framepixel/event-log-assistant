with order_events as (

    select
        event_object.object_id as order_id,
        min(case when events.event_type = 'place order' then events.event_time end) as placed_at,
        min(case when events.event_type = 'confirm order' then events.event_time end) as confirmed_at,
        min(case when events.event_type = 'pay order' then events.event_time end) as paid_at,
        count(case when events.event_type = 'payment reminder' then 1 end) as payment_reminder_count

    from {{ ref('stg_order_management__event_object') }} as event_object
    inner join {{ ref('stg_order_management__events') }} as events using (event_id)
    where event_object.qualifier = 'order'
    group by 1

),

order_customers as (

    select 
        target_object_id as order_id,
        source_object_id as customer_id

        from {{ ref('stg_order_management__object_object') }}
        where qualifier = 'places'

),

order_prices as (
    select 
        object_id as order_id,
        attribute_value::number(10, 2) as order_price

    from {{ ref('stg_order_management__object_attributes') }}
    where attribute_name = 'price'
),
        
final as (
    select 
        order_events.order_id,
        order_customers.customer_id,
        order_events.placed_at,
        order_events.confirmed_at,
        order_events.paid_at,
        order_events.payment_reminder_count,
        order_prices.order_price

    from order_events
    left join order_customers using (order_id)
    left join order_prices using (order_id)

)
select * from final