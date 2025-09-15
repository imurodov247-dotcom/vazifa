from sqlalchemy import Integer, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker


class Base(DeclarativeBase):
    pass
engine= create_engine("sqlite:///dev1.db")
Session = sessionmaker(bind=engine)




class Users(Base):
    __tablename__ = "users"

    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    name : Mapped[str]= mapped_column(String(50))
    password: Mapped[str] = mapped_column(String())

Base.metadata.create_all(engine)

def get_db():
    session=Session()
    try :
        print("session olish ishladi")
        yield session
    finally:
        print("session close ham ishladi")
        session.close()
