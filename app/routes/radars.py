from fastapi import APIRouter, HTTPException, Query
from app.clean import clean
from app.schemas import Radar

router = APIRouter(prefix="/radars", tags=["radars"])

# Chargé une seule fois, au démarrage de l'API
df = clean("data/raw/radars.csv")
# NaN / NaT -> None, sinon Pydantic et le JSON les refusent
df = df.astype(object).where(df.notna(), None)


@router.get("", response_model=list[Radar])
def lister(
    type_de_radar: str | None = None,            # filtre optionnel : ?type_de_radar=ETF
    limit: int = Query(100, ge=1, le=1000),      # entre 1 et 1000
    offset: int = Query(0, ge=0),                # pour paginer
):
    resultat = df
    if type_de_radar:
        resultat = resultat[resultat["type_de_radar"] == type_de_radar]
    return resultat.iloc[offset : offset + limit].to_dict(orient="records")


@router.get("/{numero_de_radar}", response_model=Radar)
def detail(numero_de_radar: str):
    trouve = df[df["numero_de_radar"] == numero_de_radar]
    if trouve.empty:
        raise HTTPException(status_code=404, detail="Radar introuvable")
    return trouve.iloc[0].to_dict()