from sklearn.neighbors import KNeighborsClassifier

# Features: [study_hours]
X = [[1], [2], [3], [4], [5], [6]]

# Labels: 0 = needs support, 1 = likely ready
y = [0, 0, 0, 1, 1, 1]

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X, y)

prediction = model.predict([[4.5]])
print("Predicted class:", prediction[0])