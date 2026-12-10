import datetime

from fastapi import APIRouter, HTTPException
from fastapi.openapi.utils import status_code_ranges
from fastapi.params import Depends
from pydantic import BaseModel, field_validator, Field, ConfigDict
from fastapi_restful.cbv import cbv
from sqlalchemy import true
from sqlalchemy.orm import Session

import models
from auth import verify_api_key
from routers.base import BaseAPI
from database import get_db

router = APIRouter(
    prefix="/robots",
    tags=["robots"]
)

class RobotCreate(BaseModel):
    name: str
    modell : str



class RobotResponse(RobotCreate):
    id: int


@cbv(router)
class Robots(BaseAPI):
    db : Session = Depends(get_db)
    api_key: str = Depends(verify_api_key)

    @router.get("/", response_model=list[RobotResponse])
    def get_robots(self):
        return self.db.query(models.Robot).all()


    @router.get("/{robot_id}", response_model=RobotResponse)
    def get_robot_by_id(self, robot_id: int):
        return self.get_or_404(self.db, models.Robot, robot_id)

    @router.post("/", response_model=RobotCreate)
    def create_robot(self, item: RobotCreate):
        robot = models.Robot(name=item.name, modell=item.modell)
        self.db.add(robot)
        self.db.commit()
        self.db.refresh(robot)
        return item

    @router.delete("/{id}")
    def delete_robot(self, id:int):
        robot = self.get_or_404(self.db, models.Robot, id)
        self.db.delete(robot)
        self.db.commit()
        return HTTPException(status_code=200, detail="Robot deleted successfully")


