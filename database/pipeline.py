import argparse

from .connection import DatabaseConnection
from .create_db import DatabaseCreator
from .create_tables import TableCreator
from .load_data import DataLoader


class DatabasePipeline:
    """
    Điều phối toàn bộ giai đoạn đẩy dữ liệu:
    1. Tạo DB -> 2. Tạo bảng -> 3. Nạp dữ liệu
    Chỉ cần gọi .run() một lần.
    """

    def __init__(self, db: DatabaseConnection | None = None):
        self.db = db or DatabaseConnection()
        self.db_creator = DatabaseCreator(self.db)
        self.table_creator = TableCreator(self.db)
        self.loader = DataLoader(self.db)

    def run(self, reset: bool = False) -> None:
        print("=== BẮT ĐẦU GIAI ĐOẠN DATABASE ===")
        self.db_creator.run()
        self.table_creator.run()
        self.loader.run(reset=reset)
        print("=== KẾT THÚC GIAI ĐOẠN DATABASE ===")


if __name__ == "__main__":
    # Cho phép chạy độc lập: python -m database.pipeline
    parser = argparse.ArgumentParser()
    parser.add_argument("--reset", action="store_true", help="Xóa và nạp lại dữ liệu")
    args = parser.parse_args()
    DatabasePipeline().run(reset=args.reset)