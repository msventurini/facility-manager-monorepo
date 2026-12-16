# coding=utf-8
from typing import TypedDict


class SerializableVehicle(TypedDict):
    tipo: str
    placa: str
    modelo: str
