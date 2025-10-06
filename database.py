from typing import TypeVar


M = TypeVar("M")


class DataBase:
    """Provides methods for interacting with a database."""

    def __init__(self, name: str):
        self.name = name
        self.tables = {}

    def create_table(self, t_name: str):
        """Create a table."""
        if t_name in self.tables:
            raise ValueError("Table with this name already exists")
        self.tables[t_name] = []

    def get_table(self, name: str):
        """Get a table object from the database by name."""
        return self.tables.get(name)

    def add_to_table(self, table: str, item: M):
        """Insert values into a table."""
        insert_to = self.get_table(table)
        if insert_to is None:
            raise KeyError(f"Table '{table}' does not exist")
        insert_to.append(item)


class User:
    """User object containing name and phone fields."""

    def __init__(self, name: str, phone: str):
        self.name = name
        self.phone = phone

    def __repr__(self):
        return f"{self. name}: {self.phone}"


db = DataBase("my_database")
db.create_table("users")
