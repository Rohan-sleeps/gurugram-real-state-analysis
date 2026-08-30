import pandas as pd

import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv('data of gurugram real Estate.csv')
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

df['Area']= pd.to_numeric(df['Area'], errors='coerce')
print(df.info())
df['Rate per sqft'] = pd.to_numeric(df['Rate per sqft'], errors='coerce')
costliest_flat = df.loc[df['Price'].idxmax()]
print(costliest_flat)


highest_rate_per_sqft = df.groupby('Locality')['Rate per sqft'].max()
print(highest_rate_per_sqft)
'''The highest rate per sqft is in DLF Camellias, Sector 42, with a rate of 74,000.0 per sqft. The property type is a 6 BHK Apartment, with a total price of 1,226,300,000.0 and an area of 16,500 sqft. The builder name is Provident Capital, and it is not approved by RERA. The company name is DLF.'''
ready_to_move_price = df[df['Status'] == 'Ready to move']['Price'].mean()
under_construction_price = df[df['Status'] == 'Under Construction']['Price'].mean()

if ready_to_move_price > under_construction_price:
    print(True)
else:
    print(False)

RERA_approved_properties = df[df['RERA Approval'] == 'Approved by RERA']['Price'].mean()
RERA_not_approved_properties = df[df['RERA Approval'] == 'Not approved by RERA']['Price'].mean()
print(f'Average approved price: {RERA_approved_properties}')
print(f'Average non-approved price: {RERA_not_approved_properties}')

if RERA_approved_properties > RERA_not_approved_properties:
    print("RERA approved properties command a price premium")
else:
    print("RERA approved properties do not command a price premium")

sns.scatterplot(data=df, x='Area', y='Price')
plt.show()

most_expensive_property_type = df.groupby('BHK_Count')['Rate per sqft'].mean().idxmax()
print(most_expensive_property_type)
top_5_builders = df.groupby('Builder Name')["Price"].mean().sort_values(ascending=False).head(5)
print("the top 5 builders with the highest average price are:")
print(top_5_builders.to_string())
