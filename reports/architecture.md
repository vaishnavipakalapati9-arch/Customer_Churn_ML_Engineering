
# Customer Churn Prediction - System Architecture

```mermaid
flowchart TD
    A[IBM Telco Customer Dataset] --> B[Data Inspection and EDA]
    B --> C[Data Preprocessing]
    C --> D[Train Validation Test Split]
    D --> E[Model Training and Comparison]
    E --> F[Final Logistic Regression Pipeline]
    F --> G[Saved Model: Joblib Artifact]

    H[Customer Input] --> I[FastAPI Application]
    G --> I
    I --> J[Pydantic Input Validation]
    J --> K[Preprocessing and Prediction]
    K --> L[Churn Prediction and Probability]

    G --> M[Drift Monitoring]
    A --> M
    I --> N[API Performance Benchmark]
```

## Architecture Explanation

1. Dataset: IBM Telco Customer Churn data provides customer information.
2. Data preparation: Data inspection, preprocessing and EDA prepare the dataset.
3. Model development: Logistic Regression and Random Forest are evaluated, with Logistic Regression selected.
4. Model storage: The complete pipeline is saved using Joblib.
5. API serving: FastAPI accepts customer information and returns churn predictions.
6. Monitoring: PSI measures feature distribution changes, while benchmarking measures API performance.
