import uvicorn
from fastapi import FastAPI
import api
from models import Base, engine

Base.metadata.create_all(engine)

app=FastAPI()

app.include_router(api.router)

uvicorn.run(app)

