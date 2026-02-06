import pandas as pd
import numpy as np

np.random.seed(42)
N = 60000

departments = ["HR", "IT", "Sales", "Finance", "Operations"]
job_roles = ["Executive", "Manager", "Senior", "Junior"]

df = pd.DataFrame({
    "Age": np.random.randint(22, 60, N),
    "MonthlyIncome": np.random.randint(2000, 20000, N),
    "YearsAtCompany": np.random.randint(0, 35, N),
    "JobLevel": np.random.randint(1, 6, N),
    "Department": np.random.choice(departments, N),
    "JobRole": np.random.choice(job_roles, N),
    "WorkLifeBalance": np.random.randint(1, 5, N),
    "JobSatisfaction": np.random.randint(1, 5, N),
})

# Industry logic for attrition
risk_score = (
    (df["MonthlyIncome"] < 5000).astype(int) +
    (df["YearsAtCompany"] < 2).astype(int) +
    (df["JobSatisfaction"] <= 2).astype(int) +
    (df["WorkLifeBalance"] <= 2).astype(int)
)

df["Attrition"] = (risk_score >= 2).astype(int)

df.to_csv("data/hr_attrition_dataset.csv", index=False)
print("✅ Dataset generated with", len(df), "rows")
