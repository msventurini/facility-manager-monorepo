from dataclasses import dataclass


@dataclass
class History_log:
    action: str
    car_plate: str
    parking_fee: float | None = None