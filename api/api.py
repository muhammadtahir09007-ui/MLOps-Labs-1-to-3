"""REST API for the image classifier."""

import io

from fastapi import FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from PIL import Image, UnidentifiedImageError

from mylib import logic

app = FastAPI(title="Image classifier API")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    """Home page of the API."""
    return templates.TemplateResponse(request=request, name="home.html")


@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "ok"}


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    """Predict the class of the uploaded image."""
    data = await file.read()
    try:
        image = Image.open(io.BytesIO(data))
    except UnidentifiedImageError as error:
        raise HTTPException(status_code=400, detail="Invalid image") from error
    label = logic.predict_class(image)
    return {"label": label}


@app.post("/resize")
async def resize(
    file: UploadFile = File(...),
    width: int = Form(...),
    height: int = Form(...),
):
    """Resize the uploaded image to the given size."""
    data = await file.read()
    try:
        image = Image.open(io.BytesIO(data))
    except UnidentifiedImageError as error:
        raise HTTPException(status_code=400, detail="Invalid image") from error
    new_image = logic.resize_image(image, width, height)
    return {"width": new_image.size[0], "height": new_image.size[1]}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
