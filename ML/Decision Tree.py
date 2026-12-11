#9.Decision Tree(zoo)

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree, export_text
from sklearn.metrics import accuracy_score
df = pd.read_csv("zoo.csv")
X = df.drop(columns=["animal_name", "class_type"], errors="ignore")
y = df["class_type"]

X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.2, random_state=42
)

model = DecisionTreeClassifier()
model.fit(X_train, y_train)
print("Training Accuracy:", model.score(X_train, y_train))
print("Testing Accuracy:", model.score(X_test, y_test))
print("Decision Tree:")
print(export_text(model, feature_names=list(X.columns)))
plt.figure(figsize=(15, 8))
plot_tree(model, feature_names=X.columns,
class_names=True, filled=True)
plt.show()
