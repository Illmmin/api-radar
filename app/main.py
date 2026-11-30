from fastapi import FastAPI
from app.clean import clean
from app.schemas import Radar

app = FastAPI()
df = clean("data/raw/radars.csv")
df = df.astype(object).where(df.notna(), None)

@app.get("/radars", response_model=list[Radar])
def lister():
    return df.head(100).to_dict(orient="records")