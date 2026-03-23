import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# LOAD DATA

bmw_df = pd.read_csv("bmw_dataset_new.csv")


# INTRODUCE MISSING VALUES

bmw_df.loc[::10, 'Mileage'] = np.nan


# Scatter Plot Before Cleaning
plt.figure()
plt.scatter(bmw_df['Mileage'], bmw_df['Price'])
plt.title("Scatter Plot BEFORE Cleaning (Mileage vs Price)")
plt.xlabel("Mileage")
plt.ylabel("Price")
plt.show()

# Bar Graph Before Cleaning
plt.figure()
bmw_df['Fuel'].value_counts().plot(kind='bar')
plt.title("Bar Graph BEFORE Cleaning (Fuel Count)")
plt.xlabel("Fuel Type")
plt.ylabel("Count")
plt.show()


bmw_df['Mileage'] = bmw_df['Mileage'].fillna(bmw_df['Mileage'].mean())


# AFTER CLEANING


# Scatter Plot After Cleaning
plt.figure()
plt.scatter(bmw_df['Mileage'], bmw_df['Price'])
plt.title("Scatter Plot AFTER Cleaning (Mileage vs Price)")
plt.xlabel("Mileage")
plt.ylabel("Price")
plt.show()

# Bar Graph After Cleaning
plt.figure()
bmw_df['Fuel'].value_counts().plot(kind='bar')
plt.title("Bar Graph AFTER Cleaning (Fuel Count)")
plt.xlabel("Fuel Type")
plt.ylabel("Count")
plt.show()