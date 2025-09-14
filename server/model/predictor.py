import tensorflow as tf
import pandas as pd
import os
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

MODEL_DIR = "saved_models"

def train_and_save_model(selected_model='neural'):
    data = pd.read_csv("data/prices.csv")
    X = data.drop("price", axis=1)
    y = data["price"].values.reshape(-1, 1)

    x_scaler = MinMaxScaler()
    y_scaler = MinMaxScaler()
    X_scaled = x_scaler.fit_transform(X)
    y_scaled = y_scaler.fit_transform(y)

    X_train, X_test, y_train, y_test = train_test_split(X_scaled, y_scaled, test_size=0.2)

    os.makedirs(MODEL_DIR, exist_ok=True)
    joblib.dump(x_scaler, f"{MODEL_DIR}/x_scaler.pkl")
    joblib.dump(y_scaler, f"{MODEL_DIR}/y_scaler.pkl")

    if selected_model == 'random_forest':
        rf_model = RandomForestRegressor(n_estimators=100)
        rf_model.fit(X_train, y_train.ravel())
        joblib.dump(rf_model, f"{MODEL_DIR}/rf_model.pkl")
        return rf_model
    else:
        nn_model = tf.keras.Sequential([
            tf.keras.layers.Dense(64, activation='relu'),
            tf.keras.layers.Dense(32, activation='relu'),
            tf.keras.layers.Dense(1)
        ])
        nn_model.compile(optimizer='adam', loss='mse')
        nn_model.fit(X_train, y_train, epochs=100, batch_size=8, validation_data=(X_test, y_test))
        nn_model.save(f"{MODEL_DIR}/price_model.h5")
        return nn_model

def predict_price_neural(data):
    model = tf.keras.models.load_model(f"{MODEL_DIR}/price_model.h5", compile=False)
    x_scaler = joblib.load(f"{MODEL_DIR}/x_scaler.pkl")
    y_scaler = joblib.load(f"{MODEL_DIR}/y_scaler.pkl")
    df = pd.DataFrame([data])
    df_scaled = x_scaler.transform(df)
    pred_scaled = model.predict(df_scaled)
    return float(y_scaler.inverse_transform(pred_scaled)[0][0])

def predict_price_forest(data):
    model = joblib.load(f"{MODEL_DIR}/rf_model.pkl")
    x_scaler = joblib.load(f"{MODEL_DIR}/x_scaler.pkl")
    y_scaler = joblib.load(f"{MODEL_DIR}/y_scaler.pkl")
    df = pd.DataFrame([data])
    df_scaled = x_scaler.transform(df)
    pred_scaled = model.predict(df_scaled).reshape(-1, 1)
    return float(y_scaler.inverse_transform(pred_scaled)[0][0])
