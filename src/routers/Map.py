from fastapi import APIRouter, HTTPException
from fastapi.params import Depends
from pydantic import BaseModel, field_validator, Field, ConfigDict
from fastapi_restful.cbv import cbv
from sqlalchemy.orm import Session

import models
from auth import verify_api_key
from database import get_db
from routers.base import BaseAPI

router = APIRouter(
    prefix="/maps",
    tags=["maps"]
)

class MapCreate(BaseModel):
    model_config = ConfigDict(ser_json_bytes="base64",val_json_bytes="base64")
    mapsession_id: int
    name:str
    methode: str
    width: int
    height: int
    ursprung: str
    karte: bytes
    resolution: float


class MapResponse(MapCreate):
    id: int




@cbv(router)
class Maps(BaseAPI):
    db : Session = Depends(get_db)
    api_key : str = Depends(verify_api_key)

    @router.get("/", response_model=list[MapResponse])
    def get_maps(self):
        return self.db.query(models.Map).all()

    @router.get("/{id}", response_model=MapResponse)
    def get_map_by_id(self, id: int):
        return self.get_or_404(self.db, models.Map, id)

    @router.post("/", response_model=MapCreate)
    def create_loan(self, item: MapCreate):
        map = models.Map(**item.model_dump())
        self.db.add(map)
        self.db.commit()
        self.db.refresh(map)
        return map

    @router.delete("/{id}")
    def delete_loan(self, id:int):
        map = self.get_or_404(self.db, models.Map, id)
        self.db.delete(map)
        self.db.commit()
        return HTTPException(status_code=200, detail="Map deleted successfully")






