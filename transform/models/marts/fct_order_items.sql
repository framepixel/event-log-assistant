with order_items as (

    select
        object_object.target_object_id as item_id,
        object_object.source_object_id as order_id

    from {{ ref('stg_order_management__object_object') }} as object_object
    where object_object.qualifier = 'comprises'

),

packages as (
    
    select
        object_object.source_object_id as package_id,
        object_object.target_object_id as item_id

    from {{ ref('stg_order_management__object_object') }} as object_object
    where object_object.qualifier = 'contains'

),

products as (

    select
        object_object.source_object_id as item_id,
        object_object.target_object_id as product_id

    from {{ ref('stg_order_management__object_object') }} as object_object
    where object_object.qualifier = 'is a'

),

item_prices as (

    select
        object_attributes.object_id as item_id,
        object_attributes.attribute_value::number(10, 2) as item_price

    from {{ ref('stg_order_management__object_attributes') }} as object_attributes
    where object_attributes.attribute_name = 'price'

),

items_out_of_stock as (

    select
        event_object.object_id as item_id,
        count(case when events.event_type = 'item out of stock' then 1 end) as out_of_stock_count

    from {{ ref('stg_order_management__event_object') }} as event_object
    inner join {{ ref('stg_order_management__events') }} as events using (event_id)
    group by 1
),

final as (
    select 
        order_items.item_id,
        order_items.order_id,
        packages.package_id,
        products.product_id,
        item_prices.item_price,
        items_out_of_stock.out_of_stock_count

    from order_items
    left join packages using (item_id)
    left join products using (item_id)
    left join item_prices using (item_id)
    left join items_out_of_stock using (item_id)
)

select * from final