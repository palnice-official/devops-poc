from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "DevOps POC API Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/predict")
def predict(text: str):
    sentiment = "positive"

    if "bad" in text.lower():
        sentiment = "negative"

    return {
        "text": text,
        "sentiment": sentiment
    }