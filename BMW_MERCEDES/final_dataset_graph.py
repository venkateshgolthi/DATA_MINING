import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('final_dataset.csv')

# ---------- BAR PLOT ----------
# Count of cars by Brand
brand_counts = df['Brand'].value_counts()

plt.figure()
brand_counts.plot(kind='bar')
plt.xlabel('Brand')
plt.ylabel('Count')
plt.title('Number of Cars by Brand')
plt.show()


# ---------- SCATTER PLOT ----------
# Price vs Mileage
plt.figure()
plt.scatter(df['Mileage'], df['Price'])
plt.xlabel('Mileage')
plt.ylabel('Price')
plt.title('Price vs Mileage')
plt.show()