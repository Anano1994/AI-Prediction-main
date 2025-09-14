import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
import tensorflow as tf
import joblib
import os

def train_model():
    data = pd.read_csv('data/prices.csv')
    X = data.drop('price', axis=1)
    y = data['price'].values.reshape(-1, 1)  # ⬅️ Important for scaler

    # Scale input features
    x_scaler = MinMaxScaler()
    X_scaled = x_scaler.fit_transform(X)

    # Scale output prices
    y_scaler = MinMaxScaler()
    y_scaled = y_scaler.fit_transform(y)

    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(X_scaled, y_scaled, test_size=0.2)

    # Model definition
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.Dense(32, activation='relu'),
        tf.keras.layers.Dense(1)
    ])

    model.compile(optimizer='adam', loss='mse')
    model.fit(X_train, y_train, epochs=100, batch_size=8, validation_data=(X_test, y_test))

    os.makedirs("saved_models", exist_ok=True)
    model.save('saved_models/price_model.h5')
    joblib.dump(x_scaler, 'saved_models/x_scaler.pkl')
    joblib.dump(y_scaler, 'saved_models/y_scaler.pkl')

    return model

if __name__ == "__main__":
    train_model()
