import pandas as pd
car = pd.read_csv("Car Data.csv")
print(car.head())
print(car.shape)

# Find all null value in the dataset. If there is any null value in it, then fill it with the mean of that column.
q1 = car.isnull().sum()
car["Cylinders"].fillna(car["Cylinders"].mean(), inplace=True)
print(q1)

# Check what are the different types of Make are there in the dataset an the occurrance of each Make it the dataset.
q2 = car["Make"].unique()
q2_count = car["Make"].value_counts()
print(q2, q2_count)

# Show all the records where Origin is Asia or Europe.
q3 = car[car["Origin"].isin(["Asia", "Europe"])]
print(q3)

# Remove all the records where Weight is above 4000.
q4 = car[car["Weight"] < 4000]
print(q4)

# Increase all the values of "MPG_City" column by 3.
car["MPG_City"] = car["MPG_City"].apply(lambda x: x+3)
print(car.shape)
