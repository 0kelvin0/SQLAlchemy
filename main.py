import pandas as pd
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, ForeignKey, DateTime, Float, func
from datetime import datetime, timezone
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

engine = create_engine('postgresql+psycopg2://postgres:postgres@127.0.0.1:5432/SQLAlcheDB', echo=True)

meta = MetaData()

Base = declarative_base()

class Person(Base):
    __tablename__ = 'people'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)
    age = Column(Integer)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    things = relationship('Thing', back_populates="person")

class Thing(Base):
    __tablename__ = 'things'
    id = Column(Integer, primary_key=True)
    description = Column(String, nullable=False)
    value = Column(Float, nullable=False)
    owner = Column(Integer, ForeignKey('people.id'))
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    person = relationship("Person", back_populates="things")

Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
with Session() as session:
    person1 = Person(name='Charlie', age=28)
    person2 = Person(name='Mike', age=29)
    person3 = Person(name='Anna', age=24)

    thing1 = Thing(description='Laptop', value=1200, person=person1)
    thing2 = Thing(description='Iphone', value=1200, person=person1)
    thing3 = Thing(description='Gun', value=12000, person=person2)

    session.add_all([person1, person2, person3, thing1, thing2, thing3])

    join_statement = session.query(Person.name, Thing.description).join(Thing, Person.id == Thing.owner)

    results = join_statement.all()

    for row in results:
        print(row)

    group_by_statement = session.query(Thing.owner, func.sum(Thing.value).label('thing_count')).group_by(Thing.owner)
    results = group_by_statement.all()

    for row in results:
        print(row)

    results = session.query(Person.name).filter(Person.age > 25).all()
    for row in results:
        print(row)

    session.commit()  
    # All your inserts are still inside an uncommitted transaction.
    # Inside the same SQLAlchemy session, your queries work fine because SQLAlchemy can see uncommitted data.
    # But pandas creates a NEW database connection, so it only sees committed rows.



    new_data = pd.DataFrame({
        'name': ['David', 'Eva'],
        'age': [35, 22]
    })
    new_data.to_sql('people', con=engine, if_exists='append', index=False)
    df = pd.read_sql("SELECT * FROM PEOPLE", con=engine)
    print(df)
    session.close()