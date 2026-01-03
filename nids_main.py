import numpy as np
import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

st.title("AI-Based Network Intrusion Detection System")

st.write("This system uses Machine Learning to detect malicious network traffic.")

def load_data():
    data = {
        "packet_size": np.random.randint(20, 1500, 1000),
        "protocol": np.random.randint(0, 3, 1000),
        "duration": np.random.rand(1000),
        "label": np.random.randint(0, 2, 1000)
    }
    return pd.DataFrame(data)

df = load_data()

X = df.drop("label", axis=1)
y = df["label"]

if st.sidebar.button("Train Model Now"):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
    model = RandomForestClassifier()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    acc = accuracy_score(y_test, predictions)
    st.success(f"Model Trained Successfully! Accuracy: {acc:.2f}")

st.header("Live Traffic Simulator")

packet_size = st.slider("Packet Size", 20, 1500)
protocol = st.selectbox("Protocol", [0, 1, 2])
duration = st.slider("Duration", 0.0, 10.0)

if st.button("Detect Intrusion"):
    st.warning("Prediction: Normal / Attack (Demo Mode)")
