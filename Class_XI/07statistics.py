import statistics
import matplotlib.pyplot as plt

# Sample rainfall data (mm)
rainfall = [12, 18, 10, 25, 30, 22]
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

# --- Statistical Measures ---
mean_val = statistics.mean(rainfall)
median_val = statistics.median(rainfall)
mode_val = statistics.mode(rainfall)
variance_val = statistics.variance(rainfall)
std_dev = statistics.stdev(rainfall)

print("Rainfall Data:", rainfall)
print("Mean:", mean_val)
print("Median:", median_val)
print("Mode:", mode_val)
print("Variance:", round(variance_val, 2))
print("Std. deviation:", round(std_dev, 2))

# --- Line Graph ---
plt.figure(figsize=(8, 4))
plt.plot(months, rainfall, marker="o", color="blue", linestyle="-")
plt.title("Monthly Rainfall (Line Graph)")
plt.xlabel("Month")
plt.ylabel("Rainfall (mm)")
plt.grid(True)
plt.show()

# --- Bar Graph ---
plt.figure(figsize=(8, 4))
plt.bar(months, rainfall, color="skyblue", edgecolor="black")
plt.title("Monthly Rainfall (Bar Graph)")
plt.xlabel("Month")
plt.ylabel("Rainfall (mm)")
plt.grid(axis="y")
plt.show()