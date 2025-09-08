from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv, dotenv_values


load_dotenv()
engine = create_engine(f"postgresql://{os.getenv('user')}:{os.getenv('password')}@{os.getenv('host')}:{os.getenv('port')}/{os.getenv('database')}")
sessionLocal = sessionmaker(
    autocommit = False, #Evite que chaque requête n'ailles en une seule fois sans verification
    autoflush= False,
    bind= engine, #spécifie quelle db doit être utilisé tout le temps
)

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()
