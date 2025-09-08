from fastapi import FastAPI
from database import engine
from models.base import Base
from routes import auth

app = FastAPI()
app.include_router(auth.Router, prefix='/auth') #prefix nous dit qu'on a surapposé un chemin /auth au chemin principal d'API




Base.metadata.create_all(engine)