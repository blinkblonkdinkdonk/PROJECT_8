import pandas as pd
import matplotlib.pyplot as plt

countries_df=pd.read_csv('Countries Data.csv')
countries=countries_df
print(countries.head(3))

c_52=countries.loc[countries['year']==1952]
print(c_52.head( ))


c_07=countries.loc[countries['year']==2007]
print(c_07.head( ))

print(type(c_52))

c_merge=c_52.merge(c_07,left_on='country',right_on='country')
print(c_merge.head())

c_merge.drop(['year_x','year_y'], axis=1)
print(c_merge.head())

c_merge['population_growth']= c_merge['population_y']-c_merge['population_x']
print(c_merge.head())

print(31889923-8425333)

print("shape and type of merged DataFrame:", c_merge.shape, type(c_merge))

c_merge = c_merge.sort_values("population_growth", ascending=False).head(10)
print(c_merge.head(10))

names=['China','India','United States','Indonesia','Brazil','Pakistan','Nigeria','Bangladesh','Nigeria','Mexico', 'Philippines']
pop_grow=(c_merge['population_growth'] / 10**6)

plt.figure(figsize=(15,9))
plt.bar(names, pop_grow, width=0.6)
plt.xlabel('Country')
plt.ylabel('Population Growth (in millions)')
plt.title('Top 10 Countries with Highest Population Growthfrom 1952 to 2007')
plt.xticks(rotation=45)

for x,y in zip (names,pop_grow):
    label="({:.2f}".format(y)
    plt.annotate(label,(x,y),textcoords="offset points",xytext=(0,10),ha='center')

plt.show()