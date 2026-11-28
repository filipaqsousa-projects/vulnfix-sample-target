"""Small service used as the target of the remediation system."""

from __future__ import annotations

from pathlib import Path

import requests
import yaml
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

BASE = Path(__file__).parent
templates = Jinja2Templates(directory=str(BASE / "templates"))
app = FastAPI(title="Sample service")


class ConfigIn(BaseModel):
    text: str


def fetch_json(url: str) -> dict:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json()


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/greet/{name}", response_class=HTMLResponse)
def greet(request: Request, name: str):
    return templates.TemplateResponse(request, "greeting.html", {"name": name})


@app.post("/config/parse")
def parse_config(payload: ConfigIn) -> dict:
    data = yaml.safe_load(payload.text)
    if not isinstance(data, dict):
        raise HTTPException(status_code=422, detail="config must be a mapping")
    return {"keys": sorted(data)}


@app.get("/upstream")
def upstream(url: str = "https://example.invalid/data.json") -> dict:
    return fetch_json(url)
