class Order:
    def __init__(self, employee, student, books, order_date):
        self._employee = employee
        self._student = student
        self._books = books  # lista obiektów klasy Book
        self._order_date = order_date

    def __str__(self):
        books_str = "".join(str(book) for book in self._books)
        return (
            f"Order: {self._order_date}, "
            f"Employee: {self._employee._first_name} {self._employee._last_name}, "
            f"Student: {self._student._name}, "
            f"Books: {books_str}"
        )