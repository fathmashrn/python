'''
Using the Fashion MNIST dataset (fashion-mnist_test.csv), build a CNN with Keras to classify clothing images: (a) Take the first 2,000
rows, split them 80/20, reshape the images to 28×28×1 and normalize the pixel values to the range 0–1. (b) Use Conv2D (16 filters, 3×3,
ReLU), MaxPooling (2×2), Flatten, Dense (32, ReLU) and Dense (10, Softmax). (c) Train for 10 epochs and plot the accuracy curve. (d)
Print the test accuracy, and the predicted and actual labels for 5 test images. Dataset: fashion-mnist_test.csv
'''

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Conv2D, MaxPooling2D, Flatten, Input

df=pd.read_csv('fashion-mnist_test.csv')
df.head(2000)

y=df.iloc[:,0]
X=df.iloc[:,1:]

X=X.reshape(-1,28,28,1)/255.0

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

model=Sequential([
    Input(shape=(28,28,1)),
    Conv2D(16,(3,3),activation='relu'),
    MaxPooling2D((2,2)),
    Flatten(),
    Dense(32,activation='relu'),
    Dense(10,activation='softmax')
])

model.compile(optimizer='adam',loss='sparse_categorical_crossentropy',metrics=['accuracy'])

history=model.fit(X_train,y_train,epochs=10)

plt.plot(history.history['accuracy'])
plt.xlabel('Epochs')
plt.ylabel('Accuracy')
plt.show()

loss,accuracy=model.evaluate(X_test,y_test)
print('Test accuracy:',accuracy)

predictions=model.predict(X_test[:5])
predicted_labels=np.argmax(predictions,axis=1)
actual_labels=y_test[:5]

print('Predicted labels:',predicted_labels)
print('Actual labels:',actual_labels)
