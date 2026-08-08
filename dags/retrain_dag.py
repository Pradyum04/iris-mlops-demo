"""
Sample DAG for the "What is Airflow?" walkthrough.

This is NOT run live during the workshop — standing up Airflow on top of
everything else in one session is exactly the kind of scope creep that
breaks a 2-hour demo. Show this file on screen, point at the pieces, done.

It illustrates how the pipeline built during the workshop could stay alive
long-term: retrain the model on a schedule, then hand off a fresh model.pkl
to the FastAPI service instead of shipping the model once and letting it go
stale.
"""

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta


def retrain_model():
    from sklearn.datasets import load_iris
    from sklearn.ensemble import RandomForestClassifier
    import joblib

    iris = load_iris()
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(iris.data, iris.target)
    joblib.dump(model, "/opt/airflow/models/model.pkl")
    print("Model retrained and saved.")


def notify_team():
    print("Retraining complete. New model.pkl is ready for deployment.")


default_args = {
    "owner": "cloud-native-pune",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="retrain_iris_model",
    default_args=default_args,
    description="Weekly retrain of the Iris classifier",
    schedule_interval="@weekly",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    tags=["mlops", "workshop-demo"],
) as dag:

    retrain_task = PythonOperator(
        task_id="retrain_model",
        python_callable=retrain_model,
    )

    notify_task = PythonOperator(
        task_id="notify_team",
        python_callable=notify_team,
    )

    retrain_task >> notify_task
