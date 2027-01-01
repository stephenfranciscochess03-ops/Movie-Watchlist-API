from pydantic import BaseModel, Field, ConfigDict

class MovieBase(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    year: str = Field(min_length=1, max_length=6)

class PostMovie(MovieBase):
    pass

class MovieResponse(MovieBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    watched: bool = Field(default=False)

class ChangeMovie(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    title: str = Field(min_length=1, max_length=100)
    year: str = Field(min_length=1, max_length=6)
    watched: bool = Field(default=False)
