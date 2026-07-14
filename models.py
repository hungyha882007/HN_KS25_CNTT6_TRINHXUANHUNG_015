from sqlaichemy import Column , Interger , String 
from database import Base 
class AssetsModel(Base): 
   __table__ = "it_assets"
   id = Column(Interger , primary_key = True , autoincrement = True )
   asset_name = Column(String(255))
   asset_type = Column(String(255))
   assigned_to = Column(String(255))
   status = Column(String(255))