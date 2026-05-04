import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Load trained model (make sure model.h5 is in same folder)
model = load_model('model.h5')

# Class labels (must match training order)
class_labels = [
    'Healthy',
    'Powdery Mildew',
    'Downy Mildew',
    'Bacterial Blight',
    'Rust'
]

def predict_disease(image_path):
    try:
        # Load image
        img = image.load_img(image_path, target_size=(28, 28))

        # Convert to array
        img_array = image.img_to_array(img)

        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)

        # Normalize
        img_array = img_array / 255.0

        # Predict
        prediction = model.predict(img_array)

        # Get result
        predicted_class = np.argmax(prediction, axis=1)[0]
        confidence = float(np.max(prediction) * 100)

        return class_labels[predicted_class], confidence

    except Exception as e:
        return f"Error: {str(e)}", 0