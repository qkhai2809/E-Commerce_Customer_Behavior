from pathlib import Path

import pandas as pd
from sqlalchemy import text

from .connection import DatabaseConnection

# Đường dẫn tính từ file này lên root dự án
PROJECT_ROOT = Path(__file__).resolve().parent.parent


class DataLoader:
    """
    Đọc CSV đã làm sạch và đẩy vào SQL.
    Tự động kiểm tra dữ liệu cũ; hỗ trợ --reset.
    Mọi bảng nạp trong 1 transaction duy nhất.
    """

    # (tên bảng SQL, tên file CSV) - đúng thứ tự bảng con sau cha
    SOURCES = [
        ("customers_dim", "customers_cleaned.csv"),
        ("products_dim",  "products_cleaned.csv"),
        ("sales_fact",    "sales_cleaned.csv"),
        ("order_bridge",  "orders_cleaned.csv"),
    ]

    def __init__(
        self,
        db: DatabaseConnection | None = None,
        data_dir: Path = PROJECT_ROOT / "data" / "processed",
        chunksize: int = 1000,
    ):
        self.db = db or DatabaseConnection()
        self.engine = self.db.get_engine()
        self.data_dir = data_dir
        self.chunksize = chunksize

    def _read_all(self) -> dict[str, pd.DataFrame]:
        """Đọc hết CSV trước, chưa đụng vào DB."""
        return {
            table: pd.read_csv(self.data_dir / filename)
            for table, filename in self.SOURCES
        }

    def _clear_tables(self, conn) -> None:
        """Xóa theo thứ tự con -> cha để không vi phạm khóa ngoại."""
        for table, _ in reversed(self.SOURCES):
            conn.execute(text(f"DELETE FROM dbo.{table}"))
        # Reset IDENTITY cho bảng có cột tự tăng
        conn.execute(text("DBCC CHECKIDENT ('dbo.order_bridge', RESEED, 0)"))
        print("[OK] Đã xóa dữ liệu cũ.")

    def _has_data(self, conn) -> bool:
        """Kiểm tra có bảng nào đã có dữ liệu chưa."""
        for table, _ in self.SOURCES:
            result = conn.execute(text(f"SELECT COUNT(*) FROM dbo.{table}")).scalar()
            if result and result > 0:
                return True
        return False

    def run(self, reset: bool = False) -> None:
        frames = self._read_all()

        with self.engine.begin() as conn:
            # Bước kiểm soát: reset hoặc bỏ qua nếu đã có
            if reset:
                self._clear_tables(conn)
            elif self._has_data(conn):
                print("[SKIP] Bảng đã có dữ liệu. Dùng --reset để nạp lại.")
                return

            for table, _ in self.SOURCES:
                print(f"Loading {table} ({len(frames[table])} dòng)...")
                frames[table].to_sql(
                    name=table,
                    con=conn,
                    schema="dbo",
                    if_exists="append",
                    index=False,
                    chunksize=self.chunksize,
                )
        print("[OK] Nạp dữ liệu xong.")