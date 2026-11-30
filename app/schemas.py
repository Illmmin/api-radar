from datetime import datetime
from pydantic import BaseModel

class Radar(BaseModel):
    numero_de_radar: str
    type_de_radar: str
    date_de_mise_en_service: datetime | None = None
    vma: float | None = None
    latitude: float
    longitude: float