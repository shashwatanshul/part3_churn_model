# Model Card — D2C Customer Churn Prediction

## Intended use

Predict probability that a customer will churn in the next 60 days so the retention team can prioritize limited outreach budget.

## Not intended use

Do not use this model to deny service, hide offers unfairly, or make fully automated decisions without CRM review for high-cost interventions.

## Data

Snapshot date: `2025-09-30`. Features come from `rfm_modeling_snapshot.csv`; target is `churn_next_60d`; split is the provided train/validation/test assignment.

## Leakage prevention

Excluded from features: `customer_id`, `snapshot_date`, `churn_next_60d`, and `split`. The modeling snapshot is used as the safe feature table.

## Models trained

- Dummy majority classifier
- Logistic regression baseline
- Random forest stronger model

## Performance

```json
{
  "feature_columns": [
    "city_tier",
    "age_group",
    "acquisition_channel",
    "loyalty_tier",
    "preferred_category",
    "marketing_consent",
    "recency_days",
    "frequency_180d",
    "monetary_180d",
    "return_rate_180d",
    "avg_discount_pct_180d",
    "avg_rating_180d",
    "category_diversity_180d",
    "ticket_count_90d",
    "negative_ticket_rate_90d",
    "avg_resolution_hours_90d",
    "days_since_signup",
    "sessions_30d",
    "product_views_30d",
    "cart_adds_30d",
    "wishlist_adds_30d",
    "abandoned_carts_30d",
    "email_opens_30d",
    "campaign_clicks_30d",
    "last_visit_days_ago"
  ],
  "excluded_columns": [
    "customer_id",
    "snapshot_date",
    "churn_next_60d",
    "split"
  ],
  "models": {
    "dummy_majority": {
      "train": {
        "threshold": 0.5,
        "roc_auc": 0.5,
        "pr_auc": 0.4699,
        "accuracy": 0.5301,
        "precision": 0.0,
        "recall": 0.0,
        "f1": 0.0,
        "true_negatives": 916,
        "false_positives": 0,
        "false_negatives": 812,
        "true_positives": 0
      },
      "validation": {
        "threshold": 0.5,
        "roc_auc": 0.5,
        "pr_auc": 0.4375,
        "accuracy": 0.5625,
        "precision": 0.0,
        "recall": 0.0,
        "f1": 0.0,
        "true_negatives": 189,
        "false_positives": 0,
        "false_negatives": 147,
        "true_positives": 0
      },
      "test": {
        "threshold": 0.5,
        "roc_auc": 0.5,
        "pr_auc": 0.5,
        "accuracy": 0.5,
        "precision": 0.0,
        "recall": 0.0,
        "f1": 0.0,
        "true_negatives": 168,
        "false_positives": 0,
        "false_negatives": 168,
        "true_positives": 0
      }
    },
    "logistic_regression_baseline": {
      "train": {
        "threshold": 0.5,
        "roc_auc": 0.8867,
        "pr_auc": 0.8585,
        "accuracy": 0.8183,
        "precision": 0.8225,
        "recall": 0.782,
        "f1": 0.8018,
        "true_negatives": 779,
        "false_positives": 137,
        "false_negatives": 177,
        "true_positives": 635
      },
      "validation": {
        "threshold": 0.5,
        "roc_auc": 0.8826,
        "pr_auc": 0.8676,
        "accuracy": 0.8155,
        "precision": 0.7972,
        "recall": 0.7755,
        "f1": 0.7862,
        "true_negatives": 160,
        "false_positives": 29,
        "false_negatives": 33,
        "true_positives": 114
      },
      "test": {
        "threshold": 0.5,
        "roc_auc": 0.885,
        "pr_auc": 0.8787,
        "accuracy": 0.8006,
        "precision": 0.7919,
        "recall": 0.8155,
        "f1": 0.8035,
        "true_negatives": 132,
        "false_positives": 36,
        "false_negatives": 31,
        "true_positives": 137
      }
    },
    "random_forest_stronger": {
      "train": {
        "threshold": 0.5,
        "roc_auc": 0.9247,
        "pr_auc": 0.9113,
        "accuracy": 0.8403,
        "precision": 0.8463,
        "recall": 0.8067,
        "f1": 0.826,
        "true_negatives": 797,
        "false_positives": 119,
        "false_negatives": 157,
        "true_positives": 655
      },
      "validation": {
        "threshold": 0.5,
        "roc_auc": 0.88,
        "pr_auc": 0.8652,
        "accuracy": 0.8065,
        "precision": 0.8015,
        "recall": 0.7415,
        "f1": 0.7703,
        "true_negatives": 162,
        "false_positives": 27,
        "false_negatives": 38,
        "true_positives": 109
      },
      "test": {
        "threshold": 0.5,
        "roc_auc": 0.8844,
        "pr_auc": 0.8678,
        "accuracy": 0.7946,
        "precision": 0.8194,
        "recall": 0.756,
        "f1": 0.7864,
        "true_negatives": 140,
        "false_positives": 28,
        "false_negatives": 41,
        "true_positives": 127
      }
    }
  },
  "final_model": "random_forest_stronger",
  "selected_threshold": 0.22,
  "business_threshold_rule": "Maximize F2 on validation subject to precision >= 0.55 and recall >= 0.75; fallback to best F1.",
  "final_model_metrics_at_selected_threshold": {
    "validation": {
      "threshold": 0.22,
      "roc_auc": 0.88,
      "pr_auc": 0.8652,
      "accuracy": 0.6845,
      "precision": 0.5851,
      "recall": 0.9592,
      "f1": 0.7268,
      "true_negatives": 89,
      "false_positives": 100,
      "false_negatives": 6,
      "true_positives": 141
    },
    "test": {
      "threshold": 0.22,
      "roc_auc": 0.8844,
      "pr_auc": 0.8678,
      "accuracy": 0.6667,
      "precision": 0.6029,
      "recall": 0.9762,
      "f1": 0.7455,
      "true_negatives": 60,
      "false_positives": 108,
      "false_negatives": 4,
      "true_positives": 164
    }
  }
}
```

## Threshold

Selected threshold: `0.22`. The threshold favors recall while keeping precision reasonable because missing a likely churner is usually costlier than contacting one extra customer, but blanket discounting is still avoided.

## Top drivers

| feature                 |   importance |
|:------------------------|-------------:|
| recency_days            |    0.301781  |
| last_visit_days_ago     |    0.183044  |
| monetary_180d           |    0.0902298 |
| frequency_180d          |    0.0655002 |
| category_diversity_180d |    0.0521072 |
| product_views_30d       |    0.0443145 |
| avg_discount_pct_180d   |    0.043137  |
| days_since_signup       |    0.0358523 |
| sessions_30d            |    0.0345612 |
| cart_adds_30d           |    0.0183519 |
| avg_rating_180d         |    0.014325  |
| wishlist_adds_30d       |    0.0129823 |
| return_rate_180d        |    0.0126324 |
| abandoned_carts_30d     |    0.0112182 |
| email_opens_30d         |    0.011023  |

## Limitations

- Labels treat no purchase in the 60-day window as churn; this may misclassify customers with naturally longer purchase cycles.
- Campaign history may reflect prior business rules and can encode selection bias.
- Static demographic buckets and city tier should be monitored for unfair disparate impact.
- The model predicts risk, not the best treatment; campaign A/B tests are needed for causal retention lift.

## Monitoring needs

Track input drift, prediction distribution, calibration, false positive/false negative review, API errors, business outcomes by segment, and retraining triggers such as performance decay or major campaign changes.