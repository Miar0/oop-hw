import pytest
from src.task_04_abstraction import DatabaseConnector, MockSQLDatabase, MockCSVDatabase, fetch_data


def test_cannot_instantiate_abstract_class():
    with pytest.raises(TypeError):
        DatabaseConnector("localhost", 5432)


def test_sql_connect_sets_is_connected():
    db = MockSQLDatabase("localhost", 5432)
    db.connect()
    assert db.is_connected is True


def test_sql_disconnect_sets_is_connected_false():
    db = MockSQLDatabase("localhost", 5432)
    db.connect()
    db.disconnect()
    assert db.is_connected is False


def test_sql_execute_returns_correct_data():
    db = MockSQLDatabase("localhost", 5432)
    db.connect()
    result = db.execute("SELECT * FROM users")
    assert result == ["alice", "bob"]


def test_sql_execute_unknown_table_returns_empty():
    db = MockSQLDatabase("localhost", 5432)
    db.connect()
    result = db.execute("SELECT * FROM orders")
    assert result == []


def test_sql_execute_unsupported_query_raises():
    db = MockSQLDatabase("localhost", 5432)
    db.connect()
    with pytest.raises(ValueError, match="Unsupported query"):
        db.execute("DROP TABLE users")


def test_run_query_raises_when_not_connected():
    db = MockSQLDatabase("localhost", 5432)
    with pytest.raises(ConnectionError, match="Not connected"):
        db.run_query("SELECT * FROM users")


def test_run_query_works_when_connected():
    db = MockSQLDatabase("localhost", 5432)
    db.connect()
    result = db.run_query("SELECT * FROM products")
    assert result == ["laptop", "phone"]


def test_csv_connect_execute_disconnect():
    db = MockCSVDatabase("localhost", 0, "data.csv")
    db.connect()
    assert db.is_connected is True
    result = db.execute("anything")
    assert result == ["row1_from_data.csv", "row2_from_data.csv"]
    db.disconnect()
    assert db.is_connected is False


def test_fetch_data_with_sql():
    db = MockSQLDatabase("localhost", 5432)
    result = fetch_data(db, "SELECT * FROM users")
    assert result == ["alice", "bob"]


def test_fetch_data_with_csv():
    db = MockCSVDatabase("localhost", 0, "report.csv")
    result = fetch_data(db, "any query")
    assert result == ["row1_from_report.csv", "row2_from_report.csv"]


def test_fetch_data_leaves_connector_disconnected():
    db = MockSQLDatabase("localhost", 5432)
    fetch_data(db, "SELECT * FROM users")
    assert db.is_connected is False


def test_missing_execute_raises_on_instantiation():
    class IncompleteDB(DatabaseConnector):
        def connect(self):
            self._connected = True
            return True

        def disconnect(self):
            self._connected = False

    with pytest.raises(TypeError):
        IncompleteDB("localhost", 5432)


def test_is_connected_is_read_only():
    db = MockSQLDatabase("localhost", 5432)
    with pytest.raises(AttributeError):
        db.is_connected = True
