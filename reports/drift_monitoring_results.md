
# Customer Churn Prediction - Drift Monitoring

## Monitoring Method
Population Stability Index (PSI) was used to compare
training and test dataset feature distributions.

## Numerical Feature Results

| Feature | PSI |
|---|---:|
| tenure | 0.0084 |
| MonthlyCharges | 0.0149 |
| TotalCharges | 0.0093 |

## Categorical Feature Results

| Feature | PSI |
|---|---:|
| Contract | 0.0005 |
| InternetService | 0.0003 |
| PaymentMethod | 0.0003 |

## Interpretation

All six monitored features have PSI values below 0.10.
This indicates little evidence of distribution drift
between the training and test datasets.

## Proposed Monitoring Strategy

- Monitor numerical and categorical input distributions.
- Calculate PSI regularly using incoming customer data.
- Investigate features when PSI reaches 0.10 or higher.
- Investigate significant drift when PSI exceeds 0.25.
- Monitor prediction distributions and API response latency.
- Evaluate model performance when actual customer
  churn outcomes become available.

## Limitation

The current analysis compares training and test splits
from the same dataset. Future production monitoring
will require newly collected customer data.
