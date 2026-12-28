select
    event_id,
    event_type,
    convert_timezone('UTC', event_time::timestamp_tz)::timestamp_ntz as event_time,
    nullif(accepted, 'Unknown')::boolean as accepted,
    action,
    application_type,
    nullif(credit_score, 'Unknown')::number(18, 2) as credit_score,
    event_origin,
    nullif(first_withdrawal_amount, 'Unknown')::number(18, 2) as first_withdrawal_amount,
    nullif(loan_goal, 'Unknown') as loan_goal,
    nullif(monthly_cost, 'Unknown')::number(18, 2) as monthly_cost,
    nullif(number_of_terms, 'Unknown')::number(18, 2) as number_of_terms,
    nullif(offer_id, 'Unknown') as offer_id,
    nullif(offered_amount, 'Unknown')::number(18, 2) as offered_amount,
    nullif(requested_amount, 'Unknown')::number(18, 2) as requested_amount,
    nullif(selected, 'Unknown')::boolean as selected,
    case_id,
    idx,
    lifecycle,
    resource,
    source_event_id

from {{ source('bpic2017', 'events') }}