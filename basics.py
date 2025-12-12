
"""
This is the simplest demo of SQL code using SQLAlchemy.
"""

from sqlalchemy import create_engine, text

# engine = create_engine('sqlite:///example.db', echo=True)
engine = create_engine('postgresql+psycopg2://postgres:postgres@localhost:5432/sqlExampleDB', echo=True)

with engine.connect() as connection:
    connection.execute(text("CREATE TABLE IF NOT EXISTS users (name str, age int)"))
    connection.commit()

# try with 
# > sqlite3 .\example.db
# > .tables
# > PRAGMA table_info(users);

from sqlalchemy.orm import Session
session = Session(engine)
session.execute(text("INSERT INTO users (name, age) VALUES (:name, :age)"), [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}])
session.commit()
# > SELECT * FROM users;
