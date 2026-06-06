from pathlib import Path
import json
import warnings
warnings.filterwarnings("ignore")

import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "outputs"
FIG_DIR = OUT_DIR / "figures"
TABLE_DIR = OUT_DIR / "tables"
TARGET = "churn_next_60d"
SPLIT = "split"
SNAPSHOT_DATE = "2025-09-30"
EXCLUDE = ["customer_id", "snapshot_date", TARGET, SPLIT]


def ensure_dirs() -> None:
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    FIG_DIR.mkdir(parents=True, exist_ok=True)


def one_hot_encoder():
    try:
        return OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    except TypeError:
        return OneHotEncoder(handle_unknown="ignore", sparse=False)


def load_snapshot() -> pd.DataFrame:
    path = DATA_DIR / "rfm_modeling_snapshot.csv"
    if not path.exists():
        raise FileNotFoundError(f"Missing {path}")
    df = pd.read_csv(path)
    required = {"customer_id", "snapshot_date", TARGET, SPLIT}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    leakage_cols = [c for c in df.columns if c.lower() in {"target", "label"} and c != TARGET]
    if leakage_cols:
        raise ValueError(f"Potential leakage columns found: {leakage_cols}")
    return df


def build_preprocessor(X: pd.DataFrame) -> tuple[ColumnTransformer, list[str], list[str]]:
    categorical = X.select_dtypes(include=["object", "category"]).columns.tolist()
    numeric = [c for c in X.columns if c not in categorical]
    numeric_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    categorical_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", one_hot_encoder()),
    ])
    preprocessor = ColumnTransformer([
        ("numeric", numeric_pipe, numeric),
        ("categorical", categorical_pipe, categorical),
    ], sparse_threshold=0)
    return preprocessor, numeric, categorical


def split_data(df: pd.DataFrame):
    X = df.drop(columns=EXCLUDE)
    y = df[TARGET].astype(int)
    masks = {name: df[SPLIT].eq(name) for name in ["train", "validation", "test"]}
    if not all(masks[name].any() for name in masks):
        raise ValueError("Expected split values train, validation, and test")
    return X, y, masks


def make_models(preprocessor: ColumnTransformer) -> dict[str, Pipeline]:
    return {
        "dummy_majority": Pipeline([
            ("preprocess", preprocessor),
            ("model", DummyClassifier(strategy="most_frequent")),
        ]),
        "logistic_regression_baseline": Pipeline([
            ("preprocess", preprocessor),
            ("model", LogisticRegression(max_iter=2000, class_weight="balanced", random_state=42)),
        ]),
        "random_forest_stronger": Pipeline([
            ("preprocess", preprocessor),
            ("model", RandomForestClassifier(
                n_estimators=300,
                max_depth=7,
                min_samples_leaf=8,
                max_features="sqrt",
                class_weight="balanced_subsample",
                random_state=42,
                n_jobs=-1,
            )),
        ]),
    }


def predict_proba_safe(model: Pipeline, X: pd.DataFrame) -> np.ndarray:
    if hasattr(model.named_steps["model"], "predict_proba"):
        proba = model.predict_proba(X)
        if proba.shape[1] == 1:
            return np.zeros(len(X))
        return proba[:, 1]
    pred = model.predict(X)
    return pred.astype(float)


def evaluate_at_threshold(y_true: pd.Series, prob: np.ndarray, threshold: float) -> dict:
    pred = (prob >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, pred, labels=[0, 1]).ravel()
    return {
        "threshold": round(float(threshold), 4),
        "roc_auc": round(float(roc_auc_score(y_true, prob)), 4) if len(np.unique(y_true)) > 1 else None,
        "pr_auc": round(float(average_precision_score(y_true, prob)), 4) if len(np.unique(y_true)) > 1 else None,
        "accuracy": round(float(accuracy_score(y_true, pred)), 4),
        "precision": round(float(precision_score(y_true, pred, zero_division=0)), 4),
        "recall": round(float(recall_score(y_true, pred, zero_division=0)), 4),
        "f1": round(float(f1_score(y_true, pred, zero_division=0)), 4),
        "true_negatives": int(tn),
        "false_positives": int(fp),
        "false_negatives": int(fn),
        "true_positives": int(tp),
    }


def choose_threshold(y_true: pd.Series, prob: np.ndarray) -> tuple[float, pd.DataFrame]:
    rows = []
    for threshold in np.round(np.arange(0.10, 0.91, 0.01), 2):
        pred = (prob >= threshold).astype(int)
        precision = precision_score(y_true, pred, zero_division=0)
        recall = recall_score(y_true, pred, zero_division=0)
        f1 = f1_score(y_true, pred, zero_division=0)
        # F2 favors recall, useful when missing a churner is more costly than contacting one extra customer.
        f2 = (5 * precision * recall / (4 * precision + recall)) if (precision + recall) else 0
        contact_rate = float(pred.mean())
        rows.append({"threshold": threshold, "precision": precision, "recall": recall, "f1": f1, "f2": f2, "contact_rate": contact_rate})
    grid = pd.DataFrame(rows)
    feasible = grid[(grid["precision"] >= 0.55) & (grid["recall"] >= 0.75)]
    if feasible.empty:
        chosen = grid.sort_values("f1", ascending=False).iloc[0]
    else:
        chosen = feasible.sort_values(["f2", "precision"], ascending=False).iloc[0]
    return float(chosen["threshold"]), grid


def feature_names(pipe: Pipeline, numeric: list[str], categorical: list[str]) -> list[str]:
    pre = pipe.named_steps["preprocess"]
    names = []
    names.extend(numeric)
    cat_pipe = pre.named_transformers_.get("categorical")
    if cat_pipe is not None and categorical:
        ohe = cat_pipe.named_steps["onehot"]
        names.extend(ohe.get_feature_names_out(categorical).tolist())
    return names


def save_feature_importance(final_model: Pipeline, numeric: list[str], categorical: list[str]) -> pd.DataFrame:
    model = final_model.named_steps["model"]
    names = feature_names(final_model, numeric, categorical)
    if hasattr(model, "feature_importances_"):
        importance = model.feature_importances_
    elif hasattr(model, "coef_"):
        importance = np.abs(model.coef_[0])
    else:
        importance = np.zeros(len(names))
    fi = pd.DataFrame({"feature": names, "importance": importance}).sort_values("importance", ascending=False).head(25)
    fi.to_csv(TABLE_DIR / "feature_importance_top25.csv", index=False)
    fi.plot(kind="barh", x="feature", y="importance", legend=False)
    plt.title("Top feature importance")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(FIG_DIR / "feature_importance_top25.png", dpi=160, bbox_inches="tight")
    plt.close()
    return fi


def interpretation(row: pd.Series) -> str:
    reasons = []
    if row.get("recency_days", 0) >= 90:
        reasons.append("stale last purchase")
    if row.get("sessions_30d", 0) <= 2:
        reasons.append("low recent app/web activity")
    if row.get("return_rate_180d", 0) >= 0.25:
        reasons.append("high return rate")
    if row.get("ticket_count_90d", 0) >= 1:
        reasons.append("recent support friction")
    if row.get("abandoned_carts_30d", 0) >= 2:
        reasons.append("cart abandonment")
    if row.get("frequency_180d", 0) >= 3 and row.get("monetary_180d", 0) >= 1000:
        reasons.append("valuable recent customer")
    return "; ".join(reasons) if reasons else "mixed signals; inspect CRM notes before action"


def write_error_analysis(df: pd.DataFrame, X_test: pd.DataFrame, y_test: pd.Series, prob: np.ndarray, threshold: float) -> None:
    pred = (prob >= threshold).astype(int)
    err = X_test.copy()
    err["customer_id"] = df.loc[X_test.index, "customer_id"].values
    err["actual_churn"] = y_test.values
    err["predicted_churn"] = pred
    err["churn_probability"] = prob
    err["error_type"] = np.where((err["actual_churn"] == 0) & (err["predicted_churn"] == 1), "false_positive", np.where((err["actual_churn"] == 1) & (err["predicted_churn"] == 0), "false_negative", "correct"))
    err["interpretation"] = err.apply(interpretation, axis=1)

    examples = pd.concat([
        err[err["error_type"] == "false_positive"].sort_values("churn_probability", ascending=False).head(5),
        err[err["error_type"] == "false_negative"].sort_values("churn_probability", ascending=True).head(5),
    ]).head(10)
    cols = ["customer_id", "error_type", "actual_churn", "predicted_churn", "churn_probability", "recency_days", "frequency_180d", "monetary_180d", "return_rate_180d", "ticket_count_90d", "sessions_30d", "last_visit_days_ago", "interpretation"]
    examples[cols].to_csv(TABLE_DIR / "error_examples.csv", index=False)

    lines = ["# Error Analysis", "", f"Decision threshold: `{threshold:.2f}`", "", "## Ten specific customer examples", ""]
    for _, r in examples.iterrows():
        lines.extend([
            f"## {r['customer_id']} — {r['error_type']}", "",
            f"Actual churn: `{int(r['actual_churn'])}`; predicted churn: `{int(r['predicted_churn'])}`; probability: `{r['churn_probability']:.3f}`.", "",
            f"Interpretation: {r['interpretation']}.", "",
            r[cols].to_frame().T.to_markdown(index=False), "",
        ])
    lines.extend([
        "## Recommended next steps", "",
        "- Review false positives to avoid unnecessary discounts to customers who would likely purchase anyway.",
        "- Review false negatives because they represent missed churners; inspect whether support issues, stockouts, or replenishment cycles were not captured.",
        "- Run campaign holdouts so retention lift is measured, not assumed.",
    ])
    (ROOT / "error_analysis.md").write_text("\n".join(lines), encoding="utf-8")


def write_model_card(metrics: dict, fi: pd.DataFrame, threshold: float, feature_cols: list[str]) -> None:
    lines = [
        "# Model Card — D2C Customer Churn Prediction", "",
        "## Intended use", "",
        "Predict probability that a customer will churn in the next 60 days so the retention team can prioritize limited outreach budget.", "",
        "## Not intended use", "",
        "Do not use this model to deny service, hide offers unfairly, or make fully automated decisions without CRM review for high-cost interventions.", "",
        "## Data", "",
        f"Snapshot date: `{SNAPSHOT_DATE}`. Features come from `rfm_modeling_snapshot.csv`; target is `churn_next_60d`; split is the provided train/validation/test assignment.", "",
        "## Leakage prevention", "",
        "Excluded from features: `customer_id`, `snapshot_date`, `churn_next_60d`, and `split`. The modeling snapshot is used as the safe feature table.", "",
        "## Models trained", "",
        "- Dummy majority classifier", "- Logistic regression baseline", "- Random forest stronger model", "",
        "## Performance", "", "```json", json.dumps(metrics, indent=2), "```", "",
        "## Threshold", "",
        f"Selected threshold: `{threshold:.2f}`. The threshold favors recall while keeping precision reasonable because missing a likely churner is usually costlier than contacting one extra customer, but blanket discounting is still avoided.", "",
        "## Top drivers", "",
        fi.head(15).to_markdown(index=False), "",
        "## Limitations", "",
        "- Labels treat no purchase in the 60-day window as churn; this may misclassify customers with naturally longer purchase cycles.",
        "- Campaign history may reflect prior business rules and can encode selection bias.",
        "- Static demographic buckets and city tier should be monitored for unfair disparate impact.",
        "- The model predicts risk, not the best treatment; campaign A/B tests are needed for causal retention lift.", "",
        "## Monitoring needs", "",
        "Track input drift, prediction distribution, calibration, false positive/false negative review, API errors, business outcomes by segment, and retraining triggers such as performance decay or major campaign changes.",
    ]
    (ROOT / "model_card.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    ensure_dirs()
    df = load_snapshot()
    X, y, masks = split_data(df)
    preprocessor, numeric, categorical = build_preprocessor(X)
    models = make_models(preprocessor)

    metrics = {"feature_columns": X.columns.tolist(), "excluded_columns": EXCLUDE, "models": {}}
    fitted = {}
    for name, pipe in models.items():
        pipe.fit(X[masks["train"]], y[masks["train"]])
        fitted[name] = pipe
        metrics["models"][name] = {}
        for split_name in ["train", "validation", "test"]:
            prob = predict_proba_safe(pipe, X[masks[split_name]])
            metrics["models"][name][split_name] = evaluate_at_threshold(y[masks[split_name]], prob, 0.50)

    final_name = "random_forest_stronger"
    final_model = fitted[final_name]
    val_prob = predict_proba_safe(final_model, X[masks["validation"]])
    threshold, threshold_grid = choose_threshold(y[masks["validation"]], val_prob)
    threshold_grid.to_csv(TABLE_DIR / "threshold_grid_validation.csv", index=False)

    metrics["final_model"] = final_name
    metrics["selected_threshold"] = round(float(threshold), 4)
    metrics["business_threshold_rule"] = "Maximize F2 on validation subject to precision >= 0.55 and recall >= 0.75; fallback to best F1."
    metrics["final_model_metrics_at_selected_threshold"] = {}
    for split_name in ["validation", "test"]:
        prob = predict_proba_safe(final_model, X[masks[split_name]])
        metrics["final_model_metrics_at_selected_threshold"][split_name] = evaluate_at_threshold(y[masks[split_name]], prob, threshold)

    fi = save_feature_importance(final_model, numeric, categorical)
    test_prob = predict_proba_safe(final_model, X[masks["test"]])
    write_error_analysis(df, X[masks["test"]], y[masks["test"]], test_prob, threshold)
    write_model_card(metrics, fi, threshold, X.columns.tolist())

    artifact = {
        "model": final_model,
        "threshold": threshold,
        "feature_columns": X.columns.tolist(),
        "numeric_columns": numeric,
        "categorical_columns": categorical,
        "target": TARGET,
        "snapshot_date": SNAPSHOT_DATE,
        "metrics": metrics,
    }
    joblib.dump(artifact, ROOT / "model.pkl")
    (ROOT / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print("Part 3 completed.")
    print("Generated model.pkl, metrics.json, error_analysis.md, model_card.md")
    print(json.dumps(metrics["final_model_metrics_at_selected_threshold"], indent=2))


if __name__ == "__main__":
    main()
