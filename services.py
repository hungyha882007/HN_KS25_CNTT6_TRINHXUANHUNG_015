from sqlalchemy.orm import Session
from typing import Optional 

from model from AssetsModel

def reponse(status_code: int , message: str , data : Any = None , error : Optional[Any] = None  ):
    return {
        "status_code " : status_code ,
        "message" : message ,
        "data" : data ,
        "error" : error 

    }

def get_all_it_assets_services(db:Session) : 
    list_it_assets = db.query(AssetsModel).all()
    return reponse(200 , "lấy toàn bộ danh sách " list_it_assets)


