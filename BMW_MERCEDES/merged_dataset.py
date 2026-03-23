import pandas as pd

bmw = pd.read_csv("bmw_dataset_new.csv")
merc = pd.read_csv("mercedes_dataset_new.csv")

# Add brand column
bmw['Brand'] = 'BMW'
merc['Brand'] = 'Mercedes'

# Combine vertically
final_df = pd.concat([bmw, merc], ignore_index=True)

final_df.to_csv("final_dataset.csv", index=False)