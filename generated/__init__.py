
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl
from datetime import datetime, timedelta, timezone
from uuid import uuid4

app = FastAPI(title="URL Shortener Service")

# In-memory prototype storage
urls = {}
analytics = {}


class URLRequest(BaseModel):
    original_url: HttpUrl
    expiration_days: int | None = None


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/api/v1/urls")
def create_url(request: URLRequest):

    if request.expiration_days is not None:
        if not 1 <= request.expiration_days <= 365:
            raise HTTPException(
                status_code=400,
                detail="Expiration must be between 1 and 365 days"
            )

    short_code = uuid4().hex[:8]

    expires_at = None

    if request.expiration_days is not None:
        expires_at = (
            datetime.now(timezone.utc)
            + timedelta(days=request.expiration_days)
        )

    urls[short_code] = {
        "original_url": str(request.original_url),
        "created_at": datetime.now(timezone.utc),
        "expires_at": expires_at
    }

    analytics[short_code] = 0

    return {
        "short_code": short_code,
        "short_url": f"http://localhost:8000/{short_code}",
        "original_url": str(request.original_url),
        "status": "created"
    }


@app.get("/{code}")
def redirect_url(code: str):

    record = urls.get(code)

    if not record:
        raise HTTPException(404, "Short URL not found")

    expires_at = record["expires_at"]

    if expires_at and datetime.now(timezone.utc) >= expires_at:
        raise HTTPException(410, "Short URL expired")

    analytics[code] += 1

    return RedirectResponse(
        url=record["original_url"],
        status_code=302
    )


@app.get("/api/v1/urls/{code}/analytics")
def get_analytics(code: str):

    if code not in urls:
        raise HTTPException(404, "Short URL not found")

    return {
        "short_code": code,
        "total_clicks": analytics[code]
    }
