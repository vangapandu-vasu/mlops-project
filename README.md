# mlops-project
# MLOps Project: Iris Classifier with CI/CD

A small end-to-end MLOps pipeline: train a model, serve it as an API, test it, and automatically build and publish a Docker image on every push.

## Tech stack
- scikit-learn (Random Forest on the Iris dataset)
- FastAPI (prediction API)
- pytest (automated test)
- Docker (packaging)
- GitHub Actions (CI/CD)
- GitHub Container Registry (image storage)

## Project structure
| File | Purpose |
|---|---|
| `train.py` | Trains the model, checks accuracy, saves `model.joblib` |
| `app.py` | Serves the model at `POST /predict` |
| `test_app.py` | Tests the API |
| `Dockerfile` | Packages the app and model into an image |
| `.github/workflows/ci.yml` | CI/CD pipeline |

## Pipeline
1. **CI:** on every push, install dependencies, train the model (fails if accuracy is below 0.9), and run pytest.
2. **CD:** if CI passes on `main`, build the Docker image and push it to `ghcr.io/vangapandu-vasu/mlops-project:latest`.

## Run the image
```
docker run -p 8000:8000 ghcr.io/vangapandu-vasu/mlops-project:latest
```
Then send a request:
```
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d '{"features": [5.1, 3.5, 1.4, 0.2]}'
```
Expected output: `{"class": 0}`
