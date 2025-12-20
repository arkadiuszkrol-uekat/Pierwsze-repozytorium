import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from zad_3.Property import Property

class House(Property):
    def __init__(self, area, rooms: int, price, address, plot: int):
        super().__init__(area, rooms, price, address)
        self._plot = plot

    def __str__(self):
        return f"Area: {self._area} and plot: {self._plot} with {self._rooms} rooms for {self._price}$ on {self._address}"