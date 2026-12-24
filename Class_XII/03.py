from sklearn.linear_model import LinearRegression 
# Illustrative data: hours studied and practice score 
X = [[1], [2], [3], [4], [5], [6]] 
y = [42, 48, 55, 61, 68, 74] 
model = LinearRegression() 
model.fit(X, y) 
print("Coefficient:", model.coef_[0]) 
print("Intercept:", model.intercept_) 
print("Predicted score at 4.5 hours:", 
model.predict([[4.5]])[0])