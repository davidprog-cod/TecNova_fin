from fastapi import FastAPI

from .controllers import auth_controller, user_controller
from .controllers.product_controller import router as product_router


app = FastAPI(
    title="Proyecto Sistema de Gestión - Backend"
)


app.include_router(auth_controller.router)
app.include_router(user_controller.router)
app.include_router(product_router)


@app.get("/")
def root():
    return {
        "mensaje": "API corriendo perfectamente"
    }


# ============================================================
# INICIAR SERVIDOR
# ============================================================

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        "backend_sistema.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )