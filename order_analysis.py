import pandas as pd
data = pd.read_excel("orders_analysis.xlsx")

total_orders = len(data)
hour_counts = data["hour"].value_counts()
peak_hour = hour_counts.idxmax()
peak_orders = hour_counts.max()

print("Total Orders:", total_orders)
print("Peak Order Hour:", peak_hour)
print("Orders in that hour:", peak_orders)