#from sqlalchemy import Column, Integer, String
#from database import Base

# Модель ссылки через sqlalchemy, заменяю на SQLModel
# class Links(Base):
#     __tablename__= "links"

#     id = Column(Integer, primary_key=True)


from sqlmodel import SQLModel, Field

class Link(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    original_url: str
    short_url: str
