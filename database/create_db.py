from connection import DatabaseConnection


class DatabaseCreator:
    """
    Tạo database nếu chưa tồn tại.
    Không còn chạy ngay khi import file.
    """

    def __init__(self, db: DatabaseConnection | None = None):
        self.db = db or DatabaseConnection()

    def run(self) -> None:
        db_name = self.db.database
        # Dùng master + autocommit vì CREATE DATABASE không chạy trong transaction
        con = self.db.connect("master", autocommit=True)
        try:
            cursor = con.cursor()
            cursor.execute(
                f"IF DB_ID(N'{db_name}') IS NULL CREATE DATABASE [{db_name}]"
            )
            print(f"[OK] Database '{db_name}' sẵn sàng.")
        finally:
            con.close()