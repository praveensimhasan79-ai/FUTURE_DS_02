import pandas as pd
import matplotlib.pyplot as plt

# load data
data = pd.read_csv(r"C:\Sales_Project\task2\WA_Fn-UseC_-Telco-Customer-Churn.csv")

# clean churn
data['Churn'] = data['Churn'].astype(str).str.strip()
data['Churn'] = data['Churn'].map({'Yes': 1, 'No': 0})
data = data.dropna(subset=['Churn'])

churn_rate = data['Churn'].mean() * 100

# style
plt.style.use('ggplot')

plt.figure(figsize=(16,6))
plt.suptitle("Customer Churn Dashboard", fontsize=18, fontweight='bold')

# 1
plt.subplot(1,3,1)
data['Churn'].value_counts().plot(kind='bar')
plt.title("Customer Status")

# 2
plt.subplot(1,3,2)
data.groupby('Contract')['Churn'].mean().plot(kind='bar')
plt.title("Churn by Contract")

# 3
plt.subplot(1,3,3)
plt.hist(data['tenure'], bins=20)
plt.title("Tenure Distribution")

plt.figtext(0.5, -0.02, f"Overall Churn Rate: {round(churn_rate,2)}%", ha='center')

plt.tight_layout()
plt.show()