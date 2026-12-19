"""Leitura dos arquivos de dados/, que são somente entrada e nunca são gravados."""

from pathlib import Path

from pydantic import TypeAdapter

from app.config import PASTA_DADOS
from app.models import Apartamento, Area, Registro, Reserva, Visitante


def _ler_lista[T: Registro](arquivo: Path, tipo: type[T]) -> list[T]:
    return TypeAdapter(list[tipo]).validate_json(arquivo.read_bytes())


def ler_apartamentos(pasta: Path = PASTA_DADOS) -> list[Apartamento]:
    return _ler_lista(pasta / "apartamentos.json", Apartamento)


def ler_areas(pasta: Path = PASTA_DADOS) -> list[Area]:
    return _ler_lista(pasta / "areas.json", Area)


def ler_reservas(pasta: Path = PASTA_DADOS) -> list[Reserva]:
    return _ler_lista(pasta / "reservas.json", Reserva)


def ler_visitantes(pasta: Path = PASTA_DADOS) -> list[Visitante]:
    return _ler_lista(pasta / "visitantes.json", Visitante)


def ler_regulamento(pasta: Path = PASTA_DADOS) -> str:
    return (pasta / "regulamento.md").read_text(encoding="utf-8")
