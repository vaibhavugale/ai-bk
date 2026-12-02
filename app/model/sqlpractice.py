
sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

from unittest import result

from sqlmodel import Field , SQLModel, Session , create_engine, select

engine =  create_engine(sqlite_url,echo=True)
class Hero(SQLModel,table=True):
    id : int | None = Field(default=None,primary_key=True)
    name:str 
    secret_name:str
    age: int | None = Field(default=None)




def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def create_heroes():
    hero_1 = Hero(name="Krish",secret_name="Gangadhar")

    session = Session(engine)

    session.add(hero_1)

    session.commit()

    session.close()
    pass

def select_heroes():
    with Session(engine) as session:

        statement = select(Hero)
        result  = session.exec(statement) # Result = Iterable

        # for hero in result:
        #     print(hero)

        # But if you want list directly on Iterable , Then you can use .all
        # Method

        hero_list = result.all()

        # Compact version

        hero_list_1 = session.exec(select(Hero)).all()

        print(hero_list)
        pass

def main():
    create_db_and_tables()
    create_heroes()

    select_heroes()

if __name__ == "__main__":
    main()

# completed topic 

# 1) Create table with SQLModel
# 2) Create Rows - with Session
# 3) 