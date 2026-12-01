import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from openai import OpenAI

from app.models import Url

load_dotenv()
app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/summarize")
def summarizer(url: Url):

    # Fetching URL
    try:
        result = httpx.get(url.url, follow_redirects=True)
        result.raise_for_status()
    except httpx.RequestError as exc:
        raise HTTPException(status_code=400, detail=f"An error occurred while requesting {exc.request.url.host}.")
    except httpx.HTTPStatusError as exc:
        raise HTTPException(status_code=400, detail=f"Provided URL gave an error {exc.response.status_code}")

    # AI Summary
    client = OpenAI()
    response = client.responses.create(
        model="gpt-6-luna",
        input=f"Give me the summary of this html content: {result.text}"
    )

    return {"url": url.url,
        "status_code": result.status_code,
            "summary": response.output_text}
