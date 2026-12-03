from fastapi import APIRouter, HTTPException
from fastapi.params import Depends
from pydantic import BaseModel, field_validator, Field, ConfigDict
from fastapi_restful.cbv import cbv
from sqlalchemy.orm import Session

import models
from database import get_db
from routers.base import BaseAPI

router = APIRouter(
    prefix="/maps",
    tags=["maps"]
)

class MapCreate(BaseModel):
    mapsession_id: int
    name:str

class MapResponse(MapCreate):
    id: int




@cbv(router)
class Maps(BaseAPI):
    db : Session = Depends(get_db)

    @router.get("/")
    def get_maps(self):

        return []

    @router.get("/{id}")
    def get_map_by_id(self, id: int):
        return self.get_or_404(self.db, models.Mapsession, id)

    @router.post("/")
    def create_loan(self):
        return []

    @router.patch("/")
    def update_loan(self):
        return []

    @router.delete("/{id}")
    def delete_loan(self, id:int):
        return []






