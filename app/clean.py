import pandas as pd

def clean(url: str) -> pd.DataFrame:

    df = pd.read_csv(url, sep=None, engine="python", encoding="cp1252")

    #Normaliser le nom des colonnes
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df = df.rename(columns={"numéro_de_radar": "numero_de_radar"})
    
    #Supprimer les doublons
    df = df.drop_duplicates()

    #changement du type str en date
    df["date_de_mise_en_service"] = pd.to_datetime(df["date_de_mise_en_service"],format="%d/%m/%Y %H:%M",errors="coerce")
    df.to_csv("radars_propre.csv", index=False)

    return df

if __name__ == "__main__":
    df = clean("data/raw/radars.csv")
    df.to_csv("data/clean/radars_propre.csv", index=False)