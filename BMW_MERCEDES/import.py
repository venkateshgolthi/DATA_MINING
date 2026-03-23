#import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#load data sets 
bmw_df = pd.read_csv("bmw_dataset_new.csv")
mercedes_df = pd.read_csv("mercedes_dataset_new.csv")

print("BMW Data:\n", bmw_df.head())
print("Mercedes Data:\n", mercedes_df.head())

#Add segment columns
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