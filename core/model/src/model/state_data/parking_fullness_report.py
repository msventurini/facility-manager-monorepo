from dataclasses import dataclass


@dataclass
class ParkingFullnessReport:
    available: int
    occupied: int
