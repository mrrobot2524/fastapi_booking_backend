from pydantic import BaseModel, Field


# Schemas for Post and Put
class Hotel(BaseModel):
    title: str
    name: str

# Schemas for Patch
class HotelPatch(BaseModel):
    title: str | None = Field(None)
    name: str | None = Field(None)