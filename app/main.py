from fastapi import FastAPI
from app.controllers import user_controller

app = FastAPI(title="Cred API")

app.include_router(user_controller.router, prefix="/users", tags=["Users"])
