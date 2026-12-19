"""Formato dos dados iniciais do condomínio."""

from datetime import date

from pydantic import BaseModel, ConfigDict


class Registro(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class Apartamento(Registro):
    numero: str
    morador: str


class Area(Registro):
    id: str
    nome: str
    taxa: float


class Reserva(Registro):
    codigo: str
    apartamento: str
    area: str
    data: date


class Visitante(Registro):
    apartamento: str
    nome: str
    data: date
