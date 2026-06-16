# Part 3 — Churn Prediction Model & Model Card

## Goal
Train a churn prediction model for the next 60 days, evaluate it with proper churn metrics, justify a threshold, analyze errors, and create a model card.

## Project Structure

```text
part3_churn_model/
├── data/                    # Raw capstone datasets & data dictionary
├── outputs/
│   ├── figures/             # Feature importance charts & ROC curves
│   └── tables/              # Feature importance tables & threshold grid search
├── src/
│   └── train_model.py       # Main model training and evaluation script
├── churn_model.ipynb        # Jupyter notebook version of the training workflow
├── error_analysis.md        # Detailed model error analysis & feature gaps
├── metrics.json             # Model performance metrics (accuracy, precision, recall, etc.)
├── model.pkl                # Trained model binary artifact (serialized classifier)
├── model_card.md            # Model Card documentation (biases, specs, intended use)
├── README.md                # Project documentation and developer info
└── requirements.txt         # Python dependencies
```

## How to run

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/train_model.py
```

Optional notebook execution:

```bash
jupyter nbconvert --to notebook --execute churn_model.ipynb --inplace
```

## Required outputs generated

- `churn_model.ipynb`
- `model.pkl`
- `metrics.json`
- `error_analysis.md`
- `model_card.md`
- extra interpretability artifacts in `outputs/`

## Leakage prevention
The model excludes `customer_id`, `snapshot_date`, `churn_next_60d`, and `split` from features. It uses the provided split column and the pre-built modeling snapshot whose features are defined as of snapshot date.

## Developer Information

- **Developer:** Shashwat Singh
- **Student Code:** IITP_AIML_2506887
- **Email:** shashwatanshul@gmail.com

