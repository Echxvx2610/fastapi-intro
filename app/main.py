from fastapi import FastAPI
from app.routes import user
from app.database import Base, engine

# Crea en la base de datos todas las tablas que estén definidas como clases hijas de Base
Base.metadata.create_all(bind=engine)

# en este caso creo la tabla para models/user.py

app = FastAPI()

# Incluir rutas
app.include_router(user.router)
