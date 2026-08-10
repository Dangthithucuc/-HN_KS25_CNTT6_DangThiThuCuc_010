from fastapi import FastAPI, Depends
from database import engine, Base, get_db, SessionLocal
from models import Movie, Ticket
from schemal import TicketCreate 

Base.metadata.create_all(bind=engine)


app = FastAPI()






