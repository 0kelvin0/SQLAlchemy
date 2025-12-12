
"""
This is the simplest demo of SQL code using SQLAlchemy.
"""

from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.exc import IntegrityError
from datetime import datetime, timezone

engine = create_engine('postgresql+psycopg2://postgres:postgres@127.0.0.1:5432/SQLAlcheDB', echo=True)

meta = MetaData()

users = Table(
    'users',
    meta,
    Column('id', Integer, primary_key=True),
    Column('name', String, nullable=False, unique=True),
    Column('age', Integer),
    Column('updated_at', DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
)

meta.create_all(engine)

with engine.connect() as conn:   
    try:
        insert_statement = users.insert().values(name='Mike', age=28)
        result = conn.execute(insert_statement)
        insert_statement = users.insert().values(name='Charlie', age=28)
        result = conn.execute(insert_statement)
        print("Inserted successfully")
    except IntegrityError:
        print("Error: Name 'Charlie' already exists. Cannot insert duplicate.")

    update_statement = users.update().where(users.c.name == 'Charlie').values(age=49)
    result = conn.execute(update_statement)

    delete_statement = users.delete().where(users.c.name == 'Mike')
    result = conn.execute(delete_statement)


# results.fetchall(): Loads all rows into memory at once as a list. Use this if you need to process the entire result set multiple times
# or perform list operations. It's simpler but uses more memory for large result sets.
# without fetchall:: Iterates over rows one by one without loading everything into memory upfront. 
# This is more memory-efficient for large datasets and is the recommended way in SQLAlchemy 2.0 for streaming results.
select_statement = users.select().where(users.c.age > 20).order_by(users.c.updated_at.desc())
results = engine.connect().execute(select_statement)
for row in results.fetchall():
    print(row)
    #formatted_time = row[3].strftime('%Y-%m-%d %H:%M:%S') if row[3] else 'N/A'
    #print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Updated: {formatted_time}")

# try with 
# > sqlite3 .\example.db
# > .tables
# > PRAGMA table_info(users);

