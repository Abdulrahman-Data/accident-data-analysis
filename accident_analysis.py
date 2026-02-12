import pandas as pd
import matplotlib.pyplot as plt

# بيانات تجريبية
data = {
    "Time": ["Morning", "Evening", "Night", "Morning", "Night", "Evening", "Morning"],
    "Location": ["City", "Highway", "City", "Highway", "City", "City", "Highway"],
    "Injuries": [2, 5, 1, 3, 0, 4, 2]
}

df = pd.DataFrame(data)

print("أول 5 صفوف من البيانات:")
print(df.head())

# حساب عدد الحوادث حسب الوقت
accidents_by_time = df["Time"].value_counts()

print("\nعدد الحوادث حسب الوقت:")
print(accidents_by_time)

# رسم بياني
accidents_by_time.plot(kind="bar")
plt.title("Number of Accidents by Time")
plt.xlabel("Time")
plt.ylabel("Count")
plt.show()
