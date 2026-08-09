from fastapi import FastAPI
from controllers import auth_controller, user_controller

app = FastAPI(title="Proyecto Sistema de Gestión - Backend")

app.include_router(auth_controller.router)
app.include_router(user_controller.router)

@app.get("/")
def root():
    return {"mensaje": "API corriendo perfectamente"}