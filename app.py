from fastapi import FastAPI
from fastapi.responses import FileResponse
import pandas as pd

app = FastAPI()


@app.get("/")
def home():
    return FileResponse("index.html")


@app.get("/api/promotions")
def promotions():

    df = pd.read_csv(
        "promotions.csv",
        header=None,
        names=[
            "id",
            "article",
            "ancien_prix",
            "nouveau_prix",
            "date"
        ],
        dtype=str,
        keep_default_na=False
    )

    return df.to_dict(orient="records")