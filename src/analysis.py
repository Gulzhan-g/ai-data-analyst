import pandas as pd
from pathlib import Path

import seaborn as sns
import matplotlib.pyplot as plt

import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

DATA_PATH = Path(__file__).parent.parent / "data" / "data.csv"

df = pd.read_csv(DATA_PATH)
#print(df.head())
# print (df.columns)
# print (df.describe())
# print(df.isnull().sum())


df["Annual Fee"] = df["Annual Fee"].astype("str")
df["Annual_Fee_clean"] = df["Annual Fee"].str.replace(r"[^\d.]","", regex=True)
df["Annual_Fee_clean"] = pd.to_numeric(df["Annual_Fee_clean"], errors="coerce")
# print(df[["Annual Fee","Annual_Fee_clean"]].head())


# print(df["Region"].value_counts())
# print(df["Issuer"].value_counts())

# sns.countplot(data=df, x="Region")
# plt.title("Cards by Region")
# # plt.show()

sns.set_theme(style="whitegrid",
    rc={ "axes.titlesize":7,
        "axes.labelsize":7,
        "xtick.labelsize":7,
        "ytick.labelsize":7,
        "font.size":7
    }
)

plt.figure(figsize=(12,8))

plt.subplot(2,3,1)
sns.countplot(data=df, x="Region")
plt.title("Cards by Region")

plt.subplot(2,3,2)
sns.histplot(df["Category"])
plt.xticks(rotation=90)
plt.title("Category")

plt.subplot(2,3,3)
sns.histplot(df["Annual_Fee_clean"], bins=20)
plt.title("Distribution of Annual Fees")

plt.subplot(2,3,4)
sns.barplot(data=df, x="Region", y="Annual_Fee_clean")
plt.title("Average Annual Fee by Region")
plt.xticks(rotation=45)

plt.subplot(2,3,5)
sns.boxplot(data=df, x="Category", y="Cashback %")
plt.title("Cashback Distribution by Category")
plt.xticks(rotation=45)

plt.subplot(2,3,6)
df["Issuer"].value_counts().head(10).plot(kind="bar")
plt.title("Top Issuers by Number of Cards")

# plt.show()

# AI_prompt_Key insights
genai.configure(api_key=api_key)
model = genai.GenerativeModel("models/gemini-flash-latest")

summary = df.describe(include="all").to_string()
columns = " ,".join(df.columns)

# print("\n=== SUMMARY FOR AI ===")
# print(summary)

prompt = f"""
You are a senior data analyst.
Analyze the dataset and respond in structured format:
Dataset columns:
{columns}
Dataset summary:
{summary}

Provide:
1. Key insights (bullet points)
2. Hidden patterns
3. Potential anomalies
4. Business recommendations (actionable)

Be concise but specific.
"""

response = model.generate_content(
    prompt,
    generation_config={"temperature": 0.3}
)

insights = response.text

print("\n=== AI INSIGHTS ===")
print(insights)

# with open("output.txt", "w", encoding="utf-8") as f:
#     f.write(insights)