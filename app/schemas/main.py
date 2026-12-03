from pydantic import BaseModel

class Ping(BaseModel):
    description: str