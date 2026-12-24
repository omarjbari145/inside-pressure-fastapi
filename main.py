
from datetime import datetime
from typing import Literal

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator

app = FastAPI(title="Inside Pressure API")

latest_measurement = None


class Measurement(BaseModel):
    deviceId: str
    type: Literal["pressure"]
    location: Literal["inside"]
    value: float = Field(strict=True, allow_inf_nan=False)
    unit: Literal["hPa"]
    timestamp: datetime

    @field_validator("deviceId")
    @classmethod
    def validate_device_id(cls, value):
        if not value.strip():
            raise ValueError("DeviceId får inte vara tomt")
        return value

    @field_validator("timestamp", mode="before")
    @classmethod
    def validate_timestamp(cls, value):
        if not isinstance(value, str):
            raise ValueError("Ogiltig tidpunkt")

        value = value.strip().replace(" +", "+").replace(" -", "-")

        try:
            timestamp = datetime.fromisoformat(value)
        except ValueError:
            raise ValueError("Ogiltig tidpunkt")

        if timestamp.utcoffset() is None:
            raise ValueError("Tidpunkten måste ha tidszon")

        return timestamp


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "detail": [
                {"field": list(error["loc"]), "message": error["msg"]}
                for error in exc.errors()
            ]
        }
    )


@app.post("/api/measurements/inside/pressure", status_code=201)
def create_measurement(measurement: Measurement):
    global latest_measurement
    latest_measurement = measurement
    return latest_measurement


@app.get("/api/measurements/inside/pressure/latest")
def get_measurement():
    if latest_measurement is None:
        raise HTTPException(
            status_code=404,
            detail="Ingen mätning finns"
        )

    return latest_measurement
