from datetime import datetime

from fastapi import APIRouter, HTTPException
from fastapi.params import Depends
from pydantic import BaseModel, field_validator, Field, ConfigDict
from fastapi_restful.cbv import cbv
from sqlalchemy import true
from sqlalchemy.orm import Session
from datetime import date
import models
from auth import verify_api_key
from database import get_db
from routers.base import BaseAPI

router = APIRouter(
    prefix="/mapsession",
    tags=["mapsesssion"]
)

class MapsessionCreate(BaseModel):
    robot_id: int
    startzeit: date
    endzeit: date
    status: str

class MapsessionResponse(MapsessionCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int



@cbv(router)
class Mapsession(BaseAPI):
    db : Session = Depends(get_db)
    api_key: str = Depends(verify_api_key)

    @router.get("/",response_model=list[MapsessionResponse])
    def get_mapsessions(self):
        return self.db.query(models.Mapsession).all()

    @router.get("/{id}", response_model=MapsessionResponse)
    def get_mapsession_by_id(self, id: int):
        return self.get_or_404(self.db, models.Mapsession, id)

    @router.post("/", response_model=MapsessionCreate)
    def create_mapsession(self, item: MapsessionCreate):
        mapsession = models.Mapsession(**item.model_dump())
        self.db.add(mapsession)
        self.db.commit()
        self.db.refresh(mapsession)
        return mapsession

    @router.delete("/{id}")
    def delete_mapsession(self, id:int):
        mapsession = self.get_or_404(self.db, models.Mapsession, id)
        self.db.delete(mapsession)
        self.db.commit()
        return HTTPException(status_code=200, detail="Mapsession deleted successfully")






