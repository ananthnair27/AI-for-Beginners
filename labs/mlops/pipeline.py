"""The same idea as a Kubeflow pipeline: each step runs in its own container.

  pip install kfp
  python pipeline.py            # writes pipeline.yaml, which you can upload to Kubeflow
  python pipeline.py --local    # runs the steps on this computer, without Kubernetes
"""
import sys

from kfp import compiler, dsl
from kfp.dsl import Dataset, Input, Metrics, Model, Output

IMAGE = "python:3.12-slim"
PACKAGES = ["scikit-learn==1.7.2", "pandas==2.3.3"]


@dsl.component(base_image=IMAGE, packages_to_install=PACKAGES)
def prepare(rows: int, train: Output[Dataset], test: Output[Dataset]):
    """Make the data, check it, and split it."""
    import pandas as pd
    from sklearn.datasets import make_classification
    from sklearn.model_selection import train_test_split

    x, y = make_classification(n_samples=rows, n_features=12, n_informative=6,
                               weights=[0.88], flip_y=0.02, random_state=1)
    table = pd.DataFrame(x, columns=[f"f{i}" for i in range(12)]).assign(left=y)
    assert len(table) >= 1000, "too few rows, so something is wrong upstream"
    assert 0.05 < table.left.mean() < 0.30, "the share of leavers is unusual"
    a, b = train_test_split(table, test_size=0.25, stratify=table.left, random_state=1)
    a.to_csv(train.path, index=False)
    b.to_csv(test.path, index=False)


@dsl.component(base_image=IMAGE, packages_to_install=PACKAGES)
def train_model(train: Input[Dataset], trees: int, model: Output[Model]):
    import pickle
    import pandas as pd
    from sklearn.ensemble import HistGradientBoostingClassifier

    table = pd.read_csv(train.path)
    fitted = HistGradientBoostingClassifier(max_iter=trees, random_state=1).fit(
        table.drop(columns="left"), table.left)
    with open(model.path, "wb") as file:
        pickle.dump(fitted, file)


@dsl.component(base_image=IMAGE, packages_to_install=PACKAGES)
def evaluate(model: Input[Model], test: Input[Dataset], metrics: Output[Metrics]) -> float:
    import pickle
    import pandas as pd
    from sklearn.metrics import average_precision_score

    table = pd.read_csv(test.path)
    with open(model.path, "rb") as file:
        fitted = pickle.load(file)
    score = average_precision_score(table.left, fitted.predict_proba(table.drop(columns="left"))[:, 1])
    metrics.log_metric("pr_auc", score)
    return float(score)


@dsl.component(base_image=IMAGE)
def release(score: float, needed: float) -> str:
    """A real one would set the alias in the model registry."""
    return "released" if score >= needed else "stopped: below the required score"


@dsl.pipeline(name="churn-training")
def churn_pipeline(rows: int = 8000, trees: int = 150, needed: float = 0.80):
    data = prepare(rows=rows)
    fitted = train_model(train=data.outputs["train"], trees=trees)
    fitted.set_cpu_limit("2").set_memory_limit("2Gi").set_retry(num_retries=2)
    result = evaluate(model=fitted.outputs["model"], test=data.outputs["test"])
    release(score=result.outputs["Output"], needed=needed)


if __name__ == "__main__":
    if "--local" in sys.argv:
        from kfp import local
        local.init(runner=local.SubprocessRunner(use_venv=False))  # uses the packages you have
        churn_pipeline()
    else:
        compiler.Compiler().compile(churn_pipeline, "pipeline.yaml")
        print("wrote pipeline.yaml")
