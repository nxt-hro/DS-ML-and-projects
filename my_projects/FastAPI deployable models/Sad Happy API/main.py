from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
import tensorflow as tf
import numpy as np
from PIL import Image
import io

# Load model once on startup
model = tf.keras.models.load_model('models/happy_sad_classifier.keras')

app = FastAPI(title="Sad vs Happy Classifier API")

@app.get("/")
def home():
    return {"message": "Sad vs Happy Classifier API is running!"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    
    if file.content_type not in ["image/jpeg", "image/png", "image/jpg"]:
        return JSONResponse(
            status_code=400,
            content={"error": "Please upload a JPG or PNG image"}
        )

    contents = await file.read()
    image = Image.open(io.BytesIO(contents)).convert("RGB")
    image = image.resize((224, 224))
    img_array = np.array(image)
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)[0][0]

    if prediction > 0.5:
        label = "Happy"
        confidence = float(prediction)
    else:
        label = "Sad"
        confidence = float(1 - prediction)

    return JSONResponse({
        "prediction": label,
        "confidence": f"{round(confidence * 100, 2)}%",
        "raw_score": float(prediction)
    })