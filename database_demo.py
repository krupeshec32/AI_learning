
import json
from database import DatabaseService


def main():

    db = DatabaseService()

    for customer_id in ["C1001", "C1002", "C9999"]:

        summary = db.get_customer_transaction_summary(
            customer_id
        )

        print(json.dumps(summary, indent=4))


if __name__ == "__main__":
    main()

