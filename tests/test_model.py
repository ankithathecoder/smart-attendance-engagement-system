from model_utils import load_model_and_encoder, predict_attention

model, encoder = load_model_and_encoder()

sample_features = [85, 1, 0.45, 150, 180]

result = predict_attention(model, encoder, sample_features)

print("Predicted Attention:", result)