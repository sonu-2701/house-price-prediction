import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
import pickle

df = pd.read_csv('dataset.csv')

X = df[['area', 'bedrooms', 'bathrooms', 'floors', 'parking', 'age', 'location']]
y = df['price']

lr = LinearRegression()
rf = RandomForestRegressor()

lr.fit(X, y)
rf.fit(X, y)

pickle.dump(lr, open('lr_model.pkl', 'wb'))
pickle.dump(rf, open('rf_model.pkl', 'wb'))