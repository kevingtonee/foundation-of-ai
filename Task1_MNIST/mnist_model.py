from tensorflow.keras.datasets import mnist
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense,Flatten
import matplotlib.pyplot as plt
import numpy as np

(x_train, y_train), (x_test, y_test) = mnist.load_data()

x_train= x_train / 255.0
x_test = x_test / 255.0

model= Sequential([
    Flatten(input_shape=(28,28)), #convert image to 1D array
    Dense(128,activation='relu'), #Hiidden layer with 128 neurons
    Dense(10,activation='softmax') #output layer for 10 digits
])

model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

history= model.fit(x_train,y_train,epochs=5)

test_loss,test_acc = model.evaluate(x_test,y_test)
print("Test Accuracy: ",test_acc)

prediction=model.predict(x_test)
predicted_label= np.argmax(prediction[0])
print("predict digit for first test image:",predicted_label)

plt.imshow(x_test[0], cmap='gray')
plt.title(f"Predicted: {predicted_label}, Actual: {y_test[0]}")
plt.axis('off')
plt.show()