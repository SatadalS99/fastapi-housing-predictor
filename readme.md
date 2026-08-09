
# California Housing Price Predictor API

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.103+-009688.svg?logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Latest-F7931E.svg?logo=scikit-learn&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Regression-yellow.svg)

An end-to-end machine learning pipeline that trains a Random Forest regression model on the California Housing dataset and deploys it as a RESTful web service using FastAPI.

This project demonstrates the transition from model development to deployment, featuring stateless API architecture, payload validation, and real-time inference.

## 🗂 Project Structure

* `train_model.py`: Fetches the dataset, trains a Random Forest model, and serializes the artifact (`housing_model.pkl`).
* `main.py`: The FastAPI application that loads the trained model and exposes a `POST` endpoint for predictions.
* `requirements.txt`: Project dependencies.

## ⚙️ Setup Instructions

This project requires Python 3.10 or higher. 

**1. Clone the repository and navigate to the project directory:**
```bash
git clone https://github.com/SatadalS99/fastapi-housing-predictor.git
cd fastapi-housing-predictor
```

**2. Create and activate a virtual environment:**
If you are using Conda (recommended):

```bash
conda create -n housing-api python=3.10 -y
conda activate housing-api

```

*(Alternatively, you can use `python3 -m venv .venv` and `source .venv/bin/activate`)*

**3. Install dependencies:**

```bash
pip install -r requirements.txt

```

## 🚀 Running the Project

**Step 1: Train the Model**
Before starting the API, you must generate the model artifact. Run the training script:

```bash
python train_model.py

```

*This will download the dataset, train the model, and save `housing_model.pkl` to your directory.*

**Step 2: Start the Server**
Launch the FastAPI server using Uvicorn:

```bash
uvicorn main:app --reload

```

## 🧪 Testing the API

Once the server is running, you can test the endpoint interactively.

1. Open your browser and navigate to the Swagger UI: `http://127.0.0.1:8000/docs`
2. Expand the **`POST /predict`** endpoint.
3. Click **Try it out** and provide a JSON payload representing the housing features.
4. Click **Execute** to receive a real-time price prediction.


