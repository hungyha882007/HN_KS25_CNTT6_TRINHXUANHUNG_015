from fastapi import FastAPI 
from sqlalchemy.orm import Session 

from database import get_db , engine , Base 
from services import (
    get_all_it_assets_services, 

)
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def api_test():
    return ("API đang chạy ")
@app.get("/it_assets")
def get_all_it_assets_services(db : Session = Depends(get_db)): 
    return get_all_it_assets_services 
@app.get("/it_assets/search")
def get_

