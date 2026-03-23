import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

mercedes_df = pd.read_csv("mercedes_dataset_new.csv")


mercedes_df.loc[::15, 'Engine'] = np.nan



# Scatter Plot Before Cleaning
plt.figure()
plt.scatter(mercedes_df['Engine'], mercedes_df['Price'])
plt.title("Scatter Plot BEFORE Cleaning (Engine vs Price)")
plt.xlabel("Engine")
plt.ylabel("Price")
plt.show()

# Bar Graph Before Cleaning
plt.figure()
mercedes_df['Transmission'].value_counts().plot(kind='bar')
plt.title("Bar Graph BEFORE Cleaning (Transmission Count)")
plt.xlabel("Transmission Type")
plt.ylabel("Count")
plt.show()


mercedes_df['Engine'] = mercedes_df['Engine'].fillna(mercedes_df['Engine'].mean())



# Scatter Plot After Cleaning
plt.figure()
plt.scatter(mercedes_df['Engine'], mercedes_df['Price'])
plt.title("Scatter Plot AFTER Cleaning (Engine vs Price)")
plt.xlabel("Engine")
plt.ylabel("Price")
plt.show()

# Bar Graph After Cleaning
plt.figure()
mercedes_df['Transmission'].value_counts().plot(kind='bar')
plt.title("Bar Graph AFTER Cleaning (Transmission Count)")
plt.xlabel("Transmission Type")
plt.ylabel("Count")
plt.show()