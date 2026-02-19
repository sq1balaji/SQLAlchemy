"""
Developed to executed raw sql code using sqlalchemy.

What is the session used for :- A Session represents a single unit of work with the database.
"""

from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

engine = create_engine("mysql+pymysql://icd_user:Admin%40sq123@localhost:3306/students", echo=True)

connector = engine.connect()

with engine.connect() as conn:
    conn.execute(text("CREATE DATABASE IF NOT EXISTS students"))
    print("✅ Database created...")

    conn.execute(text(
        """
        CREATE TABLE IF NOT EXISTS IT(name VARCHAR(20), reg_no VARCHAR(20))"""
    ))
    print("✅ Table created successfully")

    connector.commit()

session = Session(engine)
with session.connection() as conn:
    conn.execute(text(
        'INSERT INTO IT(name, reg_no) VALUES ("Bob", "22BAM036");'
    ))
    session.commit()
