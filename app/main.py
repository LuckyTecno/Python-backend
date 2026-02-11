from fastapi import FastAPI
from app.config.database import engine, Base
from app.routes import user_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Production Backend")

app.include_router(user_routes.router)
