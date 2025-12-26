from pydantic import BaseModel, Field


# Schemas for Post and Put
class Hotel(BaseModel):
    title: str
    location: str

# Schemas for Patch
class HotelPatch(BaseModel):
    title: str | None = Field(None)
    location: str | None = Field(None)