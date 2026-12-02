# Customer Churn Prediction – ML Model Engineering

## 1. Project Overview

This project develops a machine learning system to predict customer churn using customer demographic, service and account information.

The project includes data preprocessing, exploratory data analysis, model training, model evaluation, production model saving, REST API development, performance benchmarking and data drift monitoring.

## 2. Problem Statement

Customer churn occurs when customers discontinue a company's services.

The objective is to build a binary classification model that predicts whether a customer is likely to leave the service.

- Target variable: `Churn`
- No Churn: 0
- Churn: 1

## 3. Dataset

- Dataset: IBM Telco Customer Churn
- Records: 7,043
- Original features: 20 input/identifier columns plus target
- Target: `Churn`

Dataset source: https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv

## 4. Technology Stack

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- FastAPI
- Pydantic
- Uvicorn
- Joblib

## 5. Machine Learning Workflow

1. Dataset loading and inspection
2. Missing-value and duplicate checks
3. Exploratory Data Analysis
4. Feature and target separation
5. Stratified train, validation and test split
6. Numerical preprocessing and categorical encoding
7. Baseline model evaluation
8. Logistic Regression and Random Forest comparison
9. Final model selection
10. Test-set evaluation
11. Production pipeline serialization

## 6. Model Performance

Logistic Regression was selected based on its validation F1 score, recall and PR-AUC.

### Validation Results

| Metric | Result |
|---|---:|
| Accuracy | 0.7480 |
| Precision | 0.5166 |
| Recall | 0.7888 |
| F1 Score | 0.6243 |
| PR-AUC | 0.6425 |

### Final Test Results

| Metric | Result |
|---|---:|
| Accuracy | 0.7388 |
| Precision | 0.5052 |
| Recall | 0.7834 |
| F1 Score | 0.6143 |
| PR-AUC | 0.6330 |

## 7. Production Model

The complete preprocessing and Logistic Regression pipeline is saved using Joblib.

Model artifact:

`artifacts/churn_pipeline.joblib`

## 8. REST API

A FastAPI application provides two endpoints:

- `GET /health` – Checks API health and model loading status.
- `POST /predict` – Accepts customer information and returns a churn prediction and probability.

### Start the API

```bash
python -m uvicorn serving.app:app --reload
```

### API documentation

Open:

`http://127.0.0.1:8000/docs`

## 9. API Performance Benchmark

A sequential benchmark of 100 prediction requests was performed.

| Metric | Result |
|---|---:|
| Total requests | 100 |
| Successful requests | 100 |
| Failed requests | 0 |
| Average latency | 22.10 ms |
| P50 latency | 16.99 ms |
| P95 latency | 40.96 ms |
| P99 latency | 47.71 ms |
| Throughput | 45.24 requests/sec |

These measurements were collected locally using sequential requests.

## 10. Data Drift Monitoring

Population Stability Index (PSI) was implemented to compare training and test feature distributions.

Monitored features:

- tenure
- MonthlyCharges
- TotalCharges
- Contract
- InternetService
- PaymentMethod

All six monitored features had PSI values below 0.10 in the current comparison.

Future monitoring should use newly collected production data and investigate changes in input distributions and model performance.

## 11. Project Structure

```text
Customer_Churn_ML_Engineering/
│
├── artifacts/
│   └── churn_pipeline.joblib
│
├── data/
│   └── raw/
│       └── Telco-Customer-Churn.csv
│
├── reports/
│   ├── benchmark_results.md
│   └── drift_monitoring_results.md
│
├── serving/
│   └── app.py
│
├── src/
│   └── drift_monitoring.py
│
├── tests/
│   └── benchmark_api.py
│
├── Customer_Churn_ML_Engineering.ipynb
├── requirements.txt
└── README.md
```

## 12. Installation and Execution

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project folder:

```bash
cd Customer_Churn_ML_Engineering
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the API:

```bash
python -m uvicorn serving.app:app --reload
```

Run the benchmark:

```bash
python tests/benchmark_api.py
```

## 13. Limitations and Future Improvements

- Improve churn precision through threshold selection and model tuning.
- Evaluate the model using additional customer datasets.
- Perform concurrent API load testing.
- Add automated monitoring and logging.
- Evaluate model performance using delayed real-world churn labels.
- Add automated tests and deployment infrastructure.

## 14. Conclusion

This project demonstrates an end-to-end customer churn prediction workflow, from data preparation and model evaluation to API-based inference, performance benchmarking and drift monitoring.

# Customer_Churn_ML_Engineering
End-to-end Customer Churn Prediction using Machine Learning, FastAPI, performance benchmarking and drift monitoring.