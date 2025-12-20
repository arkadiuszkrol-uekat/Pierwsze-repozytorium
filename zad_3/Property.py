class Property:
    def __init__(self, area, rooms: int, price, address):
        self._area = area
        self._rooms = rooms
        self._price = price
        self._address = address

    def __str__(self):
        return f"Area: {self._area} with {self._rooms} rooms for {self._price}$ on {self._address}"