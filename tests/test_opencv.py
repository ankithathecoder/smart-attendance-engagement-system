from opencv_utils import capture_session

result = capture_session(duration=60)

print("Features:")
print(result["features"])

print("\nTime Points:")
print(result["time_points"])

print("\nAttention History:")
print(result["attention_history"])

print("\nSession Duration:")
print(result["session_duration"])