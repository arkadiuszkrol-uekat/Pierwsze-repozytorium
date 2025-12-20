import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from zad_1 import Student
from zad_2.Book import Book
from zad_2.Library import Library
from zad_2.Order import Order
from zad_2.Employee import Employee
# Tworzymy biblioteki
lib1 = Library("Bytom", "Cyryna i Metodego", "41-909", "8-18", "123-456-789")
lib2 = Library(
    "Warszawa", "ul. Pola Mokotowskie", "32-909", "9-19", "987-654-321"
)

# Tworzymy książki
book1 = Book(lib1, "2020-01-01", "Ewa", "Chodakowska", 200, "W drogę")
book2 = Book(lib1, "2019-05-12", "Andrzej", "Duda", 150, "Prezydenci i ja")
book3 = Book(lib2, "2018-07-23", "Tomek", "Pociąg", 300, "Po torach")
book4 = Book(lib2, "2021-11-30", "Kai", "Sa", 250, "ADC basics")
book5 = Book(lib1, "2022-03-15", "Arek", "Król", 180, "Chess 2.0")

# Tworzymy pracowników
emp1 = Employee(
    "Anna",
    "Kowal",
    "2020-01-01",
    "1990-05-05",
    "Warszawa",
    "ul. Kwiatowa 5",
    "00-001",
    "123-456-789",
)
emp2 = Employee(
    "Jan",
    "Nowak",
    "2019-02-10",
    "1985-03-15",
    "Kraków",
    "ul. Leśna 10",
    "30-002",
    "987-654-321",
)
emp3 = Employee(
    "Marta",
    "Wiśniewska",
    "2021-06-20",
    "1992-07-07",
    "Warszawa",
    "ul. Słoneczna 1",
    "00-003",
    "321-654-987",
)

# Tworzymy studentów
student1 = Student("Asia", [60, 70, 80])
student2 = Student("Kasia", [40, 50, 45])
student3 = Student("Basie", [55, 60, 65])

# Tworzymy zamówienia
order1 = Order(emp1, student1, [book1, book2, book5], "2023-11-30")
order2 = Order(emp2, student2, [book3, book4], "2023-11-29")

# Wyświetlamy zamówienia
print(order1)
print()
print(order2)
