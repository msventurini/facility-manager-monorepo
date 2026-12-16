# coding=utf-8
from dataclasses import dataclass


@dataclass
class HistoryLog:
    action: str
    car_plate: str
    parking_fee: float | None = None
