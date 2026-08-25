"""
Task 4 — Abstraction
Concepts: ABC, @abstractmethod, enforced contracts, @property,
          combined with encapsulation and polymorphism
"""

from __future__ import annotations
from abc import ABC, abstractmethod


class DatabaseConnector(ABC):
    @staticmethod
    def _validate_str(name: str, val: object) -> str:
        if not isinstance(val, str):
            raise TypeError(f"{name} must be a string")
        return val

    @staticmethod
    def _validate_int(name: str, val: object) -> int:
        if not isinstance(val, int):
            raise TypeError(f"{name} must be a integer")
        return val

    def __init__(self, host: str, port: int) -> None:
        """
        Store host and port as instance attributes.
        Also set self._connected = False (tracks connection state).
        """
        self._validate_str("Host", host)
        self._validate_int("Port", port)

        self.host: str = host
        self.port: int = port
        self._connected: bool = False

    @property
    def is_connected(self) -> bool:
        """Read-only property — return self._connected. No setter needed."""
        return self._connected

    @abstractmethod
    def connect(self) -> bool:
        """
        Abstract — must be implemented by every subclass.
        Should set _connected = True and return True.
        """
        pass  # YOUR CODE HERE

    @abstractmethod
    def disconnect(self) -> bool:
        """
        Abstract — must be implemented by every subclass.
        Should set _connected = False.
        """
        pass  # YOUR CODE HERE

    @abstractmethod
    def execute(self, query: str) -> list[str]:
        """
        Abstract — must be implemented by every subclass.
        Should execute the query and return a list of results.
        """
        pass  # YOUR CODE HERE

    def run_query(self, query: str):
        """
        Concrete method — do NOT override this in subclasses.
        Steps:
          1. If not connected → raise ConnectionError("Not connected")
          2. Call self.execute(query) and return its result.
        """
        self._validate_str("Query", query)

        if not self.is_connected:
            raise ConnectionError("Not connected")
        return self.execute(query)


class MockSQLDatabase(DatabaseConnector):
    def __init__(self, host: str, port: int) -> None:
        """
        Call super().__init__() to set host, port, _connected.
        Also define the in-memory data store:
            self._data = {"users": ["alice", "bob"], "products": ["laptop", "phone"]}
        """
        super().__init__(host, port)

        self._data: dict[str, list[str]] = {"users": ["alice", "bob"], "products": ["laptop", "phone"]}

    def connect(self):
        """Set _connected = True and return True."""
        self._connected = True
        return True

    def disconnect(self):
        """Set _connected = False."""
        self._connected = False
        return False

    def execute(self, query: str) -> list[str]:
        """
        Parse and run the query against self._data:
          - If query starts with "SELECT * FROM ":
              extract the table name (everything after "SELECT * FROM ")
              return self._data.get(table_name, [])
          - Otherwise → raise ValueError(f"Unsupported query: {query}")
        """
        self._validate_str("Query", query)

        if query.startswith("SELECT * FROM "):
            table_name = query.split("SELECT * FROM ")[1]
            return self._data.get(table_name, [])
        else:
            raise ValueError(f"Unsupported query: {query}")


class MockCSVDatabase(DatabaseConnector):
    def __init__(self, host: str, port: int, filename: str) -> None:
        """
        Call super().__init__() to set host, port, _connected.
        Then store filename as an instance attribute.
        """
        super().__init__(host, port)
        self._validate_str("Filename", filename)

        self.filename: str = filename

    def connect(self):
        """Set _connected = True and return True."""
        self._connected = True
        return True

    def disconnect(self):
        """Set _connected = False."""
        self._connected = False
        return False

    def execute(self, query: str) -> list[str]:
        """
        Ignore the query — simulate reading a CSV file.
        Return: [f"row1_from_{self.filename}", f"row2_from_{self.filename}"]
        """
        self._validate_str("Query", query)

        return [f"row1_from_{self.filename}", f"row2_from_{self.filename}"]


def fetch_data(connector: DatabaseConnector, query: str) -> list[str]:
    """
    A standalone function that works with ANY DatabaseConnector subclass.
    Steps:
      1. Call connector.connect()
      2. Call connector.run_query(query) and store the result
      3. Call connector.disconnect()
      4. Return the result

    IMPORTANT: do NOT use isinstance() — this must work polymorphically.
    """
    connector.connect()
    result = connector.run_query(query)
    connector.disconnect()
    return result
