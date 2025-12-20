class Book:
    def __init__(
        self,
        library,
        publication_date,
        author_name,
        author_surname,
        number_of_pages,
        title,
    ):
        self._library = library
        self._publication_date = publication_date
        self._author_name = author_name
        self._author_surname = author_surname
        self._number_of_pages = number_of_pages
        self._title = title

    def __str__(self):
        return (
            f"\nBook: {self._title}, author: {self._author_name} {self._author_surname}, "
            f"{self._number_of_pages} pages, publicated on: {self._publication_date}, "
            f"in library: {self._library._city}"
        )