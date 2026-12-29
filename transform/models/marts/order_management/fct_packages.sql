with packages as (

    select 
        objects.object_id as package_id,
        min(case when events.event_type = 'create package' then events.event_time end) as created_at,
        min(case when events.event_type = 'send package' then events.event_time end) as sent_at,
        min(case when events.event_type = 'package delivered' then events.event_time end) as delivered_at,
        count(case when events.event_type = 'failed delivery' then 1 end) as failed_delivery_count

    from {{ ref('stg_order_management__objects') }} as objects
    inner join {{ ref('stg_order_management__event_object') }} as event_object using (object_id)
    inner join {{ ref('stg_order_management__events') }} as events using (event_id)
    where objects.object_type = 'packages'
    group by 1
),

package_shippers as (

    select
        object_object.source_object_id as package_id,
        object_object.target_object_id as shipper_id

    from {{ ref('stg_order_management__object_object') }} as object_object
    where object_object.qualifier = 'shipped by'
),

package_weights as (
    
    select
        object_attributes.object_id as package_id,
        object_attributes.attribute_value::number(10, 3) as package_weight

    from {{ ref('stg_order_management__object_attributes') }} as object_attributes
    inner join {{ ref('stg_order_management__objects') }} as objects using (object_id)
    where objects.object_type = 'packages' and object_attributes.attribute_name = 'weight'
),

final as (
    select 
        packages.package_id,
        package_shippers.shipper_id,
        package_weights.package_weight,
        packages.created_at,
        packages.sent_at,
        packages.delivered_at,
        packages.failed_delivery_count

    from packages
    left join package_shippers using (package_id)
    left join package_weights using (package_id)
)

select * from final
        