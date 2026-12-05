من sklearn.linear_model استورد LinearRegression
نموذج = LinearRegression().fit([[1], [2], [3], [4]], [2, 4, 6, 8])
اطبع("التوقع لـ5:", round(float(نموذج.predict([[5]])[0]), 2))
