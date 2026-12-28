# SET 2 - EXPERIMENT 3
# Aim: Count ordered AQI categories and display severity with a Reds palette.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

categories = ["Severe","Satisfactory","Poor","Good","Very Poor","Satisfactory"]
order = ["Good","Satisfactory","Poor","Very Poor","Severe"]
df = pd.DataFrame({"AQI_Category": categories, "Month":["Nov","Jul","Dec","Aug","Jan","Jun"]})
df["AQI_Category"] = pd.Categorical(df["AQI_Category"], categories=order, ordered=True)
counts = df["AQI_Category"].value_counts().reindex(order, fill_value=0).reset_index()
counts.columns = ["AQI_Category","Count"]
plt.figure(figsize=(8, 5))
sns.barplot(data=counts, x="AQI_Category", y="Count", hue="AQI_Category",
            palette="Reds", legend=False)
plt.title("Number of Readings by AQI Category")
plt.xlabel("AQI Category (in severity order)")
plt.ylabel("Count")
plt.tight_layout()
plt.show()
print(df[["Month","AQI_Category"]].sort_values("AQI_Category"))
