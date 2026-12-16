# coding=utf-8
from typing import TypedDict

from repository.helper_data.serializable_vehicle import SerializableVehicle


class SerializableParkingSpot(TypedDict):
    numero: int
    ocupada: bool
    veiculo: SerializableVehicle | None
