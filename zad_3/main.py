import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from zad_3.Property import Property
from zad_3.House import House
from zad_3.Flat import Flat
Domek = House(140, 5, 100000, "Kwietna 5", 250)
print(Domek)
Mieszkanko = Flat(70, 2, 60000, "Armii 67", 4)
print(Mieszkanko)