from pydantic import BaseModel, Field


class HousingFeatures(BaseModel):
    square_footage: float = Field(gt=0)
    bedrooms: int = Field(ge=1)
    bathrooms: float = Field(gt=0)
    year_built: int = Field(ge=1800, le=2100)
    lot_size: float = Field(gt=0)
    distance_to_city_center: float = Field(ge=0)
    school_rating: float = Field(ge=0, le=10)
