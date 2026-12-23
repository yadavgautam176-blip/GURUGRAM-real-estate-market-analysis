import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("gurgaon_real_estate.csv")


#data cleaning

# 1 changinging all header to lower case and removing spaces and unwantedsigns
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")


# removing duplicates 
df= df.drop_duplicates()

#numeric data cleaning 
df["price"] = df["price"].astype(str).str.replace(",", "").astype(float)
df["area"] = df["area"].astype(str).str.replace(",", "").astype(int)
df["rate_per_sqft"] = df["rate_per_sqft"].astype(str).str.replace(",", "").astype(int)
# print(df["rate_per_sqft"])

#cleaning categorial colums
df["status"] = df["status"].str.strip().str.lower()
df["rera_approval"] = df["rera_approval"].str.strip().str.lower()
df["flat_type"] = df["flat_type"].str.strip().str.lower()

#Question 1: Which is the costliest flat?
costliest_flat = df.loc[df["price"].idxmax()]
print(f"The costliest flat is located in {costliest_flat ['locality']} with a price of {costliest_flat['price']}.")

#question 2 Which locality has the highest average price?
locality_avg_price = df.groupby("locality")["price"].mean()
highest_avg_price_locality = locality_avg_price.idxmax()
print(f"The locality with the highest average price is {highest_avg_price_locality} with an average price of {locality_avg_price[highest_avg_price_locality]}.")

#question 3lity has the highest rate per square foot?
locality_avg_rate_per_sqft = df.groupby("locality")["rate_per_sqft"].mean()
highest_avg_rate_per_sqft_locality = locality_avg_rate_per_sqft.idxmax()
print(f"The locality with the highest average rate per square foot is {highest_avg_rate_per_sqft_locality} with an average rate of {locality_avg_rate_per_sqft[highest_avg_rate_per_sqft_locality]}.")

#question 4: Which property type (Apartment, Floor, Plot) is the costliest?
property_type_avg_price = df.groupby("flat_type")["price"].mean()
costliest_property_type = property_type_avg_price.idxmax()
print(f"The costliest property type is {costliest_property_type} with an average price of {property_type_avg_price[costliest_property_type]}.")

#question 5: Do RERA-approved properties command a premium price

#convert the RERA approval column rows to lower case
df["rera_approval"] = df["rera_approval"].str.lower()


rera_approved_avg_price = df[df['rera_approval'] == True]['price'].mean()
rera_not_approved_avg_price = df[df['rera_approval'] == False]['price'].mean()

if rera_approved_avg_price > rera_not_approved_avg_price:
    print(f"RERA-approved properties command a premium price with an average price of {rera_approved_avg_price} compared to non-approved properties with an average price of {rera_not_approved_avg_price}.")
else:
    print(f"RERA-approved properties do not command a premium price with an average price of {rera_approved_avg_price} compared to non-approved properties with an average price of {rera_not_approved_avg_price}.")

