from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
import numpy as np

iris = load_iris()
X = iris.data
Y = iris.target
X_train,X_test,Y_train,Y_test = train_test_split(X,Y,test_size=0.2,random_state=42)
rfc = RandomForestClassifier()
rfc.fit(X_train,Y_train)

accuracy = rfc.score(X_test,Y_test)
print("RF Model - AccuracyL:",accuracy)
new_data_point = np.array([[6.2,3.4,5.4,2.3]])

prediction = rfc.predict(new_data_point)
print("RF Model - Predicted class:",prediction)
probabilities = rfc.predict_proba(new_data_point)
print("RF Model - Predicted probabilities:",probabilities)
