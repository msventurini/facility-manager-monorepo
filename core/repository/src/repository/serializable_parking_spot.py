from typing import TypedDict

from repository.serializable_vehicle import SerializableVehicle


class SerializableParkingSpot(TypedDict):
    numero: int
    ocupada: bool
    veiculo: SerializableVehicle | None
