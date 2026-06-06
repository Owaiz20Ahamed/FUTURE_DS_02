import pandas as pd

df = pd.read_csv(
    "data/WA_Fn-UseC_-Telco-Customer-Churn.csv"
)

df['TotalCharges'] = pd.to_numeric(
    df['TotalCharges'],
    errors='coerce'
)

print(df.info())

print("\nOverall Churn Rate")

print(
    (df['Churn'] == 'Yes').mean() * 100
)