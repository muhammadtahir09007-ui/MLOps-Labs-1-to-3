"""Web GUI for the image classifier (Gradio)."""

import io
import os

import gradio as gr
import requests

API_URL = os.environ.get("API_URL", "http://localhost:8000")


def predict(image):
    """Send the image to the API and return the predicted label."""
    buffer = io.BytesIO()
    image.save(buffer, format="JPEG")
    buffer.seek(0)
    files = {"file": ("image.jpg", buffer, "image/jpeg")}
    response = requests.post(f"{API_URL}/predict", files=files, timeout=90)
    return response.json()["label"]


demo = gr.Interface(
    fn=predict,
    inputs=gr.Image(type="pil"),
    outputs=gr.Textbox(label="Predicted class"),
    title="Image classifier",
)


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", "7860")),
    )
