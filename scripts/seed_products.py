import sqlite3
from pathlib import Path


def main() -> None:
    db_path = Path(__file__).resolve().parent.parent / "app.db"
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    cursor.execute("PRAGMA table_info(product)")
    columns = {row[1] for row in cursor.fetchall()}
    has_description = "description" in columns

    if has_description:
        cursor.execute(
            """
            INSERT INTO product (title, price, count, description)
            VALUES
                (?, ?, ?, ?),
                (?, ?, ?, ?)
            """,
            (
                "Headphones",
                99.9,
                5,
                "Wireless over-ear model",
                "Keyboard",
                79.5,
                10,
                "Mechanical keyboard",
            ),
        )
    else:
        cursor.execute(
            """
            INSERT INTO product (title, price, count)
            VALUES
                (?, ?, ?),
                (?, ?, ?)
            """,
            ("Headphones", 99.9, 5, "Keyboard", 79.5, 10),
        )

    connection.commit()
    connection.close()
    print("Seed completed: added 2 products")


if __name__ == "__main__":
    main()

