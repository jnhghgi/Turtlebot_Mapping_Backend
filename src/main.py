from fastapi import FastAPI, UploadFile
from pydantic import ValidationError
from fastapi.exceptions import RequestValidationError
from fastapi import Request
from starlette import status
from starlette.responses import JSONResponse


from database import engine
import models
from routers import Robot, Map, Mapsession

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="myApp", description="myApp", version="1.0.0")

app.include_router(Robot.router)
app.include_router(Map.router)
app.include_router(Mapsession.router)


@app.get("/health")
def root():
    return {
        "success": True,
        "status_code": 200,
        "message": "Hello World\nBesuche /docs für die API"
    }




if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
