# Error Analysis

Decision threshold: `0.22`

## Ten specific customer examples

## CUST01246 — false_positive

Actual churn: `0`; predicted churn: `1`; probability: `0.935`.

Interpretation: stale last purchase; low recent app/web activity.

| customer_id   | error_type     |   actual_churn |   predicted_churn |   churn_probability |   recency_days |   frequency_180d |   monetary_180d |   return_rate_180d |   ticket_count_90d |   sessions_30d |   last_visit_days_ago | interpretation                                   |
|:--------------|:---------------|---------------:|------------------:|--------------------:|---------------:|-----------------:|----------------:|-------------------:|-------------------:|---------------:|----------------------:|:-------------------------------------------------|
| CUST01246     | false_positive |              0 |                 1 |            0.935201 |            262 |                0 |               0 |                  0 |                  0 |              1 |                    60 | stale last purchase; low recent app/web activity |

## CUST01325 — false_positive

Actual churn: `0`; predicted churn: `1`; probability: `0.924`.

Interpretation: stale last purchase; low recent app/web activity.

| customer_id   | error_type     |   actual_churn |   predicted_churn |   churn_probability |   recency_days |   frequency_180d |   monetary_180d |   return_rate_180d |   ticket_count_90d |   sessions_30d |   last_visit_days_ago | interpretation                                   |
|:--------------|:---------------|---------------:|------------------:|--------------------:|---------------:|-----------------:|----------------:|-------------------:|-------------------:|---------------:|----------------------:|:-------------------------------------------------|
| CUST01325     | false_positive |              0 |                 1 |            0.924488 |            186 |                0 |               0 |                  0 |                  0 |              1 |                    43 | stale last purchase; low recent app/web activity |

## CUST01411 — false_positive

Actual churn: `0`; predicted churn: `1`; probability: `0.866`.

Interpretation: stale last purchase; low recent app/web activity.

| customer_id   | error_type     |   actual_churn |   predicted_churn |   churn_probability |   recency_days |   frequency_180d |   monetary_180d |   return_rate_180d |   ticket_count_90d |   sessions_30d |   last_visit_days_ago | interpretation                                   |
|:--------------|:---------------|---------------:|------------------:|--------------------:|---------------:|-----------------:|----------------:|-------------------:|-------------------:|---------------:|----------------------:|:-------------------------------------------------|
| CUST01411     | false_positive |              0 |                 1 |            0.866158 |            183 |                0 |               0 |                  0 |                  0 |              0 |                    51 | stale last purchase; low recent app/web activity |

## CUST01370 — false_positive

Actual churn: `0`; predicted churn: `1`; probability: `0.864`.

Interpretation: stale last purchase; low recent app/web activity.

| customer_id   | error_type     |   actual_churn |   predicted_churn |   churn_probability |   recency_days |   frequency_180d |   monetary_180d |   return_rate_180d |   ticket_count_90d |   sessions_30d |   last_visit_days_ago | interpretation                                   |
|:--------------|:---------------|---------------:|------------------:|--------------------:|---------------:|-----------------:|----------------:|-------------------:|-------------------:|---------------:|----------------------:|:-------------------------------------------------|
| CUST01370     | false_positive |              0 |                 1 |            0.863662 |            161 |                2 |         1246.04 |                  0 |                  0 |              2 |                    35 | stale last purchase; low recent app/web activity |

## CUST00437 — false_positive

Actual churn: `0`; predicted churn: `1`; probability: `0.861`.

Interpretation: stale last purchase; low recent app/web activity.

| customer_id   | error_type     |   actual_churn |   predicted_churn |   churn_probability |   recency_days |   frequency_180d |   monetary_180d |   return_rate_180d |   ticket_count_90d |   sessions_30d |   last_visit_days_ago | interpretation                                   |
|:--------------|:---------------|---------------:|------------------:|--------------------:|---------------:|-----------------:|----------------:|-------------------:|-------------------:|---------------:|----------------------:|:-------------------------------------------------|
| CUST00437     | false_positive |              0 |                 1 |            0.860831 |            151 |                1 |          729.22 |                  0 |                  0 |              0 |                    33 | stale last purchase; low recent app/web activity |

## CUST00184 — false_negative

Actual churn: `1`; predicted churn: `0`; probability: `0.112`.

Interpretation: valuable recent customer.

| customer_id   | error_type     |   actual_churn |   predicted_churn |   churn_probability |   recency_days |   frequency_180d |   monetary_180d |   return_rate_180d |   ticket_count_90d |   sessions_30d |   last_visit_days_ago | interpretation           |
|:--------------|:---------------|---------------:|------------------:|--------------------:|---------------:|-----------------:|----------------:|-------------------:|-------------------:|---------------:|----------------------:|:-------------------------|
| CUST00184     | false_negative |              1 |                 0 |            0.111842 |             14 |                3 |         2456.91 |                  0 |                  0 |              6 |                     6 | valuable recent customer |

## CUST01990 — false_negative

Actual churn: `1`; predicted churn: `0`; probability: `0.141`.

Interpretation: cart abandonment; valuable recent customer.

| customer_id   | error_type     |   actual_churn |   predicted_churn |   churn_probability |   recency_days |   frequency_180d |   monetary_180d |   return_rate_180d |   ticket_count_90d |   sessions_30d |   last_visit_days_ago | interpretation                             |
|:--------------|:---------------|---------------:|------------------:|--------------------:|---------------:|-----------------:|----------------:|-------------------:|-------------------:|---------------:|----------------------:|:-------------------------------------------|
| CUST01990     | false_negative |              1 |                 0 |            0.140917 |             59 |                4 |         3877.77 |                  0 |                  0 |             11 |                     7 | cart abandonment; valuable recent customer |

## CUST02072 — false_negative

Actual churn: `1`; predicted churn: `0`; probability: `0.192`.

Interpretation: valuable recent customer.

| customer_id   | error_type     |   actual_churn |   predicted_churn |   churn_probability |   recency_days |   frequency_180d |   monetary_180d |   return_rate_180d |   ticket_count_90d |   sessions_30d |   last_visit_days_ago | interpretation           |
|:--------------|:---------------|---------------:|------------------:|--------------------:|---------------:|-----------------:|----------------:|-------------------:|-------------------:|---------------:|----------------------:|:-------------------------|
| CUST02072     | false_negative |              1 |                 0 |            0.191611 |             35 |                7 |         4340.19 |                  0 |                  0 |              4 |                     1 | valuable recent customer |

## CUST01617 — false_negative

Actual churn: `1`; predicted churn: `0`; probability: `0.219`.

Interpretation: recent support friction; cart abandonment.

| customer_id   | error_type     |   actual_churn |   predicted_churn |   churn_probability |   recency_days |   frequency_180d |   monetary_180d |   return_rate_180d |   ticket_count_90d |   sessions_30d |   last_visit_days_ago | interpretation                            |
|:--------------|:---------------|---------------:|------------------:|--------------------:|---------------:|-----------------:|----------------:|-------------------:|-------------------:|---------------:|----------------------:|:------------------------------------------|
| CUST01617     | false_negative |              1 |                 0 |            0.218816 |             71 |                2 |         1632.85 |                  0 |                  1 |              9 |                     6 | recent support friction; cart abandonment |

## Recommended next steps

- Review false positives to avoid unnecessary discounts to customers who would likely purchase anyway.
- Review false negatives because they represent missed churners; inspect whether support issues, stockouts, or replenishment cycles were not captured.
- Run campaign holdouts so retention lift is measured, not assumed.