import pickle

# Load the saved model
with open("iris_model.pkl", "rb") as f:
    model = pickle.load(f)

# Example usage
sample = [[5.1, 3.5, 1.4, 0.2]]  # Iris-setosa
print("Predicted class:", model.predict(sample))
