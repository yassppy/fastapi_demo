import zoneinfo
from datetime import datetime

from fastapi import FastAPI, HTTPException, Request
from starlette.responses import Response

from .db import lifespan
from .routers import customers, transactions
import time

app = FastAPI(lifespan=lifespan)  # instancia de la clase FastAPI
app.include_router(customers.router)
app.include_router(transactions.router)

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.middleware("http")
async def log_request(request: Request, call_next) -> Response:
    start = time.perf_counter()

    response = await call_next(request)

    elapsed = time.perf_counter() - start

    print(
        f"{request.method} {request.url.path} "
        f"- {response.status_code} "
        f"- {elapsed:.3f}s"
    )

    return response

COUNTRY_ZONES = {
    "NI": "America/Managua",  # Nicaragua
    "CO": "America/Bogota",  # Colombia
    "MX": "America/Mexico_City",  # México
    "AR": "America/Argentina/Buenos_Aires",  # Argentina
    "PE": "America/Lima",  # Perú
    "US": "America/New_York",  # Estados Unidos
    "ES": "Europe/Madrid",  # España
    "JP": "Asia/Tokyo",  # Japón
    "AU": "Australia/Sydney",  # Australia
    "BR": "America/Sao_Paulo",  # Brasil
}


@app.get("/current-time/{iso_code}")
async def get_current_time_isocode(iso_code: str):
    iso = iso_code.upper()
    timezone_str = COUNTRY_ZONES.get(iso)
    if not timezone_str:
        raise HTTPException(
            status_code=404, detail=f"Timezone for ISO code '{iso}' not found"
        )

    try:
        timezone = zoneinfo.ZoneInfo(timezone_str)
    except zoneinfo.ZoneInfoNotFoundError:
        raise HTTPException(status_code=500, detail="Timezone configuration error")

    return {"time": datetime.now(timezone).isoformat()}
