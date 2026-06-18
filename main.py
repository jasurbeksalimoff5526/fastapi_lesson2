from fastapi import FastAPI
import products.models
from database import engine

app = FastAPI()


products.models.Base.metadata.create_all(bind=engine)


@app.get('/')
def index():
    return {'msg': 'Main'}