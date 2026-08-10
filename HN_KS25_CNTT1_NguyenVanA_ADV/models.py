from database import Base
from sqlalchemy import Column, Integer, String, Float, ForeignKey


class Movie(Base):
    __tablename__ = "movies"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    director = Column(String(100))
    
class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True, index=True)
    ticket_code = Column(String(20), unique=True, nullable=False)
    seat_number = Column(String(10), nullable=False)
    price = Column(Float, nullable=False)
    movie_id = Column(Integer,ForeignKey("movies.id"), nullable=False )
    