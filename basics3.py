
"""
This is the simplest demo of SQL code using SQLAlchemy.
"""

from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, ForeignKey, DateTime, func, select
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

things = Table(
    'things',
    meta,
    Column('id', Integer, primary_key=True),
    Column('description', String, nullable=False),
    Column('value', Integer, nullable=False),
    Column('owner', Integer, ForeignKey('users.id')),
    Column('created_at', DateTime, default=lambda: datetime.now(timezone.utc))
)

meta.drop_all(engine)
meta.create_all(engine)

with engine.connect() as conn:   
    insert_users = users.insert().values([
        {'name': 'Charlie', 'age': 28},
        {'name': 'Mike', 'age': 29},
        {'name': 'Anna', 'age': 24},
    ])

    insert_things = things.insert().values([
        {'description': 'Laptop', 'value': 1200, 'owner': 1},
        {'description': 'Iphone', 'value': 1200, 'owner': 1},
        {'description': 'Gun', 'value': 12000, 'owner': 2},
    ])

    conn.execute(insert_users)
    conn.execute(insert_things)

    #join_statement = users.join(things, users.c.id == things.c.owner)
    join_statement = users.outerjoin(things, users.c.id == things.c.owner)

    # select_statement = select([users.c.name, things.c.description]).select_from(join_statement)
    select_statement = users.select().with_only_columns([users.c.name, things.c.description]).select_from(join_statement)
    results = conn.execute(select_statement)

    for row in results.fetchall():
        print(row)

    group_by_statement = things.select().with_only_columns([things.c.owner, func.sum(things.c.value).label('thing_count')]).group_by(things.c.owner)
    results = conn.execute(group_by_statement)

    for row in results.fetchall():
        print(row)