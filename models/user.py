from models.base import Base
from sqlalchemy import TEXT, Column, VARCHAR, LargeBinary


class User(Base):
    #Classe permettant d'envoyer et recevoir des données de la base de données
    __tablename__= 'users'

    id= Column(TEXT, primary_key=True)
    name= Column(VARCHAR(100))
    email= Column(VARCHAR(100))
    password= Column(LargeBinary)

