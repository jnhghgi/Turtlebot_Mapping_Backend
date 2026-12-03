from sqlalchemy import Column, Integer, String, Date, ForeignKey, Boolean, VARCHAR, BLOB, Double
from sqlalchemy.orm import relationship

from database import Base

class Robot(Base):
    __tablename__ = "Robot"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(VARCHAR(16), index=True)
    modell = Column(VARCHAR(32), index=True)


class Mapsession(Base):
    __tablename__ = "Mapsession"
    id = Column(Integer, primary_key=True, index=True)
    robot_id = Column(Integer, ForeignKey("Robot.id"))
    startzeit = Column(Date)
    endzeit = Column(Date)
    status = Column(VARCHAR(64))

class Map(Base):
    __tablename__ = "Map"
    id = Column(Integer, primary_key=True, index=True)
    mapsession_id = Column(Integer, ForeignKey("Mapsession.id"))
    name = Column(VARCHAR(16), index=True)
    methode = Column(VARCHAR(32))
    width = Column(Integer)
    height = Column(Integer)
    ursprung = Column(VARCHAR(128))
    karte = Column(BLOB)
    resolution = Column(Double)

