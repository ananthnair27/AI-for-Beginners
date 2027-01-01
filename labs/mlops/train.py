"""Train a model, compare it with the live one, and promote it only if it's better.

  pip install mlflow scikit-learn
  python train.py            # first run: becomes the champion
  python train.py --trees 5  # a weaker model: refused

Then look around: mlflow ui --backend-store-uri sqlite:///mlflow.db
"""
import argparse

import mlflow
from mlflow.exceptions import MlflowException
from mlflow.models import infer_signature
from sklearn.datasets import make_classification
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score
from sklearn.model_selection import train_test_split

MODEL = "churn"
MUST_GAIN = 0.005  # a smaller gain than this could be luck
# A saved model can hide harmful code, so MLflow refuses types it doesn't know.
# We made this one ourselves. Never add a type to trust a file from a stranger.
OUR_TYPES = ["sklearn.ensemble._hist_gradient_boosting.predictor.TreePredictor"]


def load_data():
    """Invented members: 12% leave. Real code would read a dated snapshot."""
    x, y = make_classification(n_samples=8000, n_features=12, n_informative=6,
                               weights=[0.88], flip_y=0.02, random_state=1)
    return train_test_split(x, y, test_size=0.25, stratify=y, random_state=1)


def score(model, x, y):
    return average_precision_score(y, model.predict_proba(x)[:, 1])


def champion_score(x, y):
    """Score the live model on the SAME test data, so that the comparison is fair."""
    try:
        return score(mlflow.sklearn.load_model(f"models:/{MODEL}@champion"), x, y)
    except MlflowException:
        return None  # nothing is live yet


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--trees", type=int, default=150)
    parser.add_argument("--data-version", default="2027-01-01")
    args = parser.parse_args()

    mlflow.set_tracking_uri("sqlite:///mlflow.db")
    mlflow.set_experiment("churn")
    x_train, x_test, y_train, y_test = load_data()

    with mlflow.start_run() as run:
        mlflow.log_params({"trees": args.trees, "data_version": args.data_version})
        model = HistGradientBoostingClassifier(max_iter=args.trees, random_state=1).fit(x_train, y_train)
        new, live = score(model, x_test, y_test), champion_score(x_test, y_test)
        mlflow.log_metric("pr_auc", new)
        info = mlflow.sklearn.log_model(
            model, name="model", registered_model_name=MODEL, skops_trusted_types=OUR_TYPES,
            signature=infer_signature(x_test[:5], model.predict_proba(x_test[:5])))

        version = info.registered_model_version
        better = live is None or new >= live + MUST_GAIN
        print(f"version {version}: PR AUC {new:.3f}   live model: {'none' if live is None else f'{live:.3f}'}")
        if better:
            mlflow.MlflowClient().set_registered_model_alias(MODEL, "champion", version)
        print("promoted to champion" if better else "not promoted: it isn't better than the live model")
