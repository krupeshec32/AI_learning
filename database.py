import sqlite3
from pathlib import Path
from contextlib import closing


class DatabaseService:

    def __init__(self, db_path=None):
        self.db_path = Path(db_path) if db_path else (
                Path(__file__).resolve().parent
                / "data"
                / "transactions.db"
        )

    def get_connection(self):
        conn = sqlite3.connect(
            self.db_path.resolve().as_uri() + "?mode=ro",
            uri=True
        )

        conn.row_factory = sqlite3.Row

        return conn

    def get_customer_transactions(
            self, customer_id: str
    ) -> list[dict]:
        query = """
            SELECT
                transaction_id,
                customer_id,
                transaction_amount,
                transaction_time,
                merchant_name,
                location,
                transaction_status
            FROM transactions
            WHERE customer_id = ?
            ORDER BY transaction_time DESC,
                     transaction_id DESC
        """

        with closing(self.get_connection()) as conn:
            cursor = conn.execute(query, (customer_id,))

            rows = cursor.fetchall()

            return [dict(row) for row in rows]

    def get_customer_transaction_summary(
            self, customer_id: str
    ) -> dict:
        query = """
            WITH ranked_transactions AS (
                SELECT
                    transaction_id,
                    customer_id,
                    transaction_amount,
                    ROW_NUMBER() OVER (
                        ORDER BY transaction_time DESC,
                                 transaction_id DESC
                    ) AS rn
                FROM transactions
                WHERE customer_id = ?
                  AND transaction_status = 'COMPLETED'
            )
            SELECT
                COUNT(*) AS total_transactions,
                AVG(
                    CASE WHEN rn > 1
                    THEN transaction_amount END
                ) AS historical_average,
                MAX(
                    CASE WHEN rn = 1
                    THEN transaction_amount END
                ) AS current_amount
            FROM ranked_transactions
        """

        with closing(self.get_connection()) as conn:
            row = conn.execute(
                query, (customer_id,)
            ).fetchone()

            return {
                "customer_id": customer_id,
                "total_transactions": row["total_transactions"],
                "historical_average": row["historical_average"],
                "current_amount": row["current_amount"]
            }
