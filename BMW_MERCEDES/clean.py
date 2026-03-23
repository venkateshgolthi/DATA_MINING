
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#
bmw_df = pd.read_csv("bmw_dataset_new.csv")
mercedes_df = pd.read_csv("mercedes_dataset_new.csv")

print("BMW Data:\n", bmw_df.head())
print("Mercedes Data:\n", mercedes_df.head())

segment_map_bmw = {
    'X1':'SUV','X3':'SUV','X5':'SUV',
    '3 Series':'Sedan','5 Series':'Sedan'
}

segment_map_mercedes = {
    'GLA':'SUV','GLE':'SUV',
    'A-Class':'Sedan','C-Class':'Sedan','E-Class':'Sedan'
}

bmw_df['Segment'] = bmw_df['Model'].map(segment_map_bmw)
mercedes_df['Segment'] = mercedes_df['Model'].map(segment_map_mercedes)


bmw_df.loc[::10, 'Mileage'] = np.nan
mercedes_df.loc[::15, 'Engine'] = np.nan


plt.scatter(bmw_df['Mileage'], bmw_df['Price'])
plt.title("BMW Scatter Before Cleaning")
plt.xlabel("Mileage")
plt.ylabel("Price")
plt.show()

bmw_df['Fuel'].value_counts().plot(kind='bar')
plt.title("Fuel Distribution Before Cleaning")
plt.show()


bmw_df['Mileage'].fillna(bmw_df['Mileage'].mean(), inplace=True)
mercedes_df['Engine'].fillna(mercedes_df['Engine'].mean(), inplace=True)


plt.scatter(bmw_df['Mileage'], bmw_df['Price'])
plt.title("BMW Scatter After Cleaning")
plt.xlabel("Mileage")
plt.ylabel("Price")
plt.show()

bmw_df['Fuel'].value_counts().plot(kind='bar')
plt.title("Fuel Distribution After Cleaning")
plt.show()

# =============================
# MERGE DATASETS USING SEGMENT
# =============================
merged_df = pd.merge(
    bmw_df,
    mercedes_df,
    on='Segment',
    suffixes=('_BMW', '_Mercedes')
)

print("Merged Data:\n", merged_df.head())

