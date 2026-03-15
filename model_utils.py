import pickle
import numpy as np

MODEL_PATH = "models/attention_model.pkl"
ENCODER_PATH = "models/label_encoder.pkl"


def load_model_and_encoder():

    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)

    with open(ENCODER_PATH, "rb") as f:
        encoder = pickle.load(f)

    return model, encoder


def predict_attention(model, encoder, features):

    features_array = np.array(features).reshape(1, -1)
    
    prediction_numeric = model.predict(features_array)[0]

    prediction_label = encoder.inverse_transform([prediction_numeric])

    return prediction_label[0]