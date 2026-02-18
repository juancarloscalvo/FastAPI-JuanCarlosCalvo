from sqlalchemy import Column, Integer, String, Numeric
from db import Base

class Incidencia(Base):
    __tablename__ = "incidencias"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(100), nullable=False)
    descripcion = Column(String(500), nullable=False)
    prioridad = Column(String(20), nullable=False)
    estado = Column(String(20), nullable=False)