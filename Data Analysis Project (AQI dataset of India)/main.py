import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df=pd.read_csv("india_city_aqi_2015_2023.csv")
#correlation matrix
x=df.corr(numeric_only=True)
#highest pollutant
for i in x.index:
    if i=="aqi":
        x=x.drop(i)
matrix=x.loc[:,["aqi"]]
highest_pollutant=matrix.loc[matrix["aqi"]==matrix["aqi"].max(),:].index[0]
#print(highest_pollutant)

#plt.xlabel("AQI",fontsize=20,fontweight="bold")
#plt.ylabel(f"{highest_pollutant}",fontsize=20,fontweight="bold")

#plt.scatter(df["aqi"],df[highest_pollutant],color="red",alpha=0.75,s=1) --> scatter plot of aqi vs highest pollutant
#plt.grid()
#plt.show()

#time based analysis
df["date"]=pd.to_datetime(df["date"])
df["Year"]=df["date"].dt.year
df["Month"]=df["date"].dt.month
#figure,axes=plt.subplots(1,2,figsize=(15,10))
#axes[0].plot(df["Year"],df["aqi"],color="Blue",alpha=0.5) --> aqi vs year line graph
#axes[1].plot(df["Month"],df["aqi"],color="Red",alpha=0.5) --> aqi vs month line graph
#plt.show()

#City based analysis

cities=df.groupby("city")["aqi"].mean()
top5=cities.sort_values(ascending=False).head(5)
print(cities.sort_values(ascending=False).head(5))#top 5 more polluted cities
print(cities.sort_values(ascending=False).tail(5))#top 5 cleanest cities
plt.barh(top5.index,top5.values,color="maroon",edgecolor="black",height=0.5)

plt.show()









