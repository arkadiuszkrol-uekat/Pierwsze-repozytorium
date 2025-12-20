class Library:
    def __init__(self, city, street, zip_code, open_hours: str, phone):
        self._city = city
        self._street = street
        self._zip_code = zip_code
        self._open_hours = open_hours
        self._phone = phone

    def __str__(self):
        return (
            f"Library: {self._city}, {self._street}, {self._zip_code}, "
            f"open hours: {self._open_hours}, "
            f"phone: {self._phone}"
        )
