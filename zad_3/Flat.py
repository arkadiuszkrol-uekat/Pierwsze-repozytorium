import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from zad_3.Property import Property

class Flat(Property):
    def __init__(self, area, rooms, price, address, floor):
        super().__init__(area, rooms, price, address)
        self._floor = floor

    def __str__(self):
        return f"Area: {self._area} with {self._rooms} rooms for {self._price}$ on {self._address} on floor {self._floor}"