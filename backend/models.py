# backend/app/models.py

from sqlalchemy import Boolean, Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from .database import Base

class Vehiculo(Base):
    __tablename__ = "vehiculos"

    id = Column(Integer, primary_key=True, index=True)
    placa = Column(String, index=True, nullable=False)
    tipo_vehiculo = Column(String, nullable=False)
    descuento_ambiental = Column(Boolean, default=False)
    hora_ingreso = Column(DateTime(timezone=True), nullable=True)
    hora_salida = Column(DateTime(timezone=True), nullable=True)
    plaza_asignada = Column(Integer, nullable=False)
    valor_cobrado = Column(Float, nullable=True)
    activo = Column(Boolean, default=True)