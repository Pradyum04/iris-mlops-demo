# Iris MLOps Demo — From Notebook to Production

A hands-on workshop example demonstrating how a trained Iris classification model becomes a callable FastAPI service and a Docker container.

## Architecture

```mermaid
flowchart LR
  A[Training script] --> B[Model artifact]
  B --> C[FastAPI service]
  D[HTTP client] --> C
  C --> E[Prediction and confidence]
```

## Local setup

Use a Python virtual environment and install `requirements.txt`.

```sh
pip install -r requirements.txt
python train_model.py
uvicorn main:app --reload
```

Visit http://127.0.0.1:8000/docs. Train your own model artifact rather than loading an untrusted pickle file.

## API

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/` | Service introduction |
| GET | `/health` | Health response |
| POST | `/predict` | Iris class and confidence |

```sh
curl -X POST http://127.0.0.1:8000/predict -H 'Content-Type: application/json' -d '{"sepal_length":5.1,"sepal_width":3.5,"petal_length":1.4,"petal_width":0.2}'
```

## Container demo

```sh
docker build -t iris-api .
docker run --rm -p 8000:8000 iris-api
```

## Workshop resources

- [Speaker runbook](SPEAKER_RUNBOOK.md)
- `dags/`: workflow examples.

This is an educational demonstration, not a production ML platform. The root directory currently contains no GitHub Actions workflow directory. Commands were reviewed against the source and runbook but not executed during this documentation update.
