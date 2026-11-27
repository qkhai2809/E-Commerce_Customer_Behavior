import os
from urllib.parse import quote_plus

import pyodbc
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine


class DatabaseConnection:
    """
    Quản lý kết nối. Không còn biến global server.
    Có thể khởi tạo nhiều lần với database khác nhau.
    """

    def __init__(
        self,
        server: str = os.getenv("SQL_SERVER", r"localhost\SQLEXPRESS02"),
        database: str = "E-Commerce_Customer_Behavior",
        driver: str = "ODBC Driver 18 for SQL Server",
    ):
        self.server = server
        self.database = database
        self.driver = driver

    def _conn_str(self, database: str) -> str:
        return (
            f"DRIVER={{{self.driver}}};"
            f"SERVER={self.server};"
            f"DATABASE={database};"
            "Trusted_Connection=yes;"
            "TrustServerCertificate=yes;"
        )

    def connect(self, database: str | None = None, autocommit: bool = False):
        """Trả về pyodbc connection."""
        return pyodbc.connect(
            self._conn_str(database or self.database),
            autocommit=autocommit,
        )

    def get_engine(self, database: str | None = None) -> Engine:
        """Trả về SQLAlchemy engine."""
        connect_string = quote_plus(
            self._conn_str(database or self.database)
        )
        return create_engine(
            f"mssql+pyodbc:///?odbc_connect={connect_string}",
            fast_executemany=True,
        )