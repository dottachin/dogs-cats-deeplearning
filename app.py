import numpy as np
import streamlit as st
from PIL import Image
import tensorflow as tf
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

st.set_page_config(page_title="Dogs vs Cats", page_icon="🐶")

IMG_SIZE = (160, 160)  # taille d'entrée du modèle (MobileNetV2)


@st.cache_resource
def load_model():
    return tf.keras.models.load_model("model_cats_dogs.keras")


model = load_model()

st.title("🐶🐱 Classification Dogs vs Cats")
st.write(
    "Chargez une image de chien ou de chat : le modèle "
    "(transfer learning MobileNetV2) prédit la classe avec son niveau de confiance."
)

uploaded = st.file_uploader("Choisir une image...", type=["jpg", "jpeg", "png"])

if uploaded is not None:
    image = Image.open(uploaded).convert("RGB")
    st.image(image, caption="Image chargée", use_container_width=True)

    x = np.array(image.resize(IMG_SIZE), dtype=np.float32)
    x = preprocess_input(x)[np.newaxis, ...]

    proba_dog = float(model.predict(x, verbose=0)[0][0])

    if proba_dog > 0.5:
        label, confidence = "🐶 Chien (dog)", proba_dog
    else:
        label, confidence = "🐱 Chat (cat)", 1 - proba_dog

    st.subheader(f"Prédiction : {label}")
    st.progress(confidence)
    st.write(f"Confiance : {confidence:.1%}")
