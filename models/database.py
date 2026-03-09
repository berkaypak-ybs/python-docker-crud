from sqlalchemy import create_engine,Column,Integer,String
from sqlalchemy.orm import declarative_base,sessionmaker

Base=declarative_base()
    
class PostgreDB:
    def __init__(self,user,password,port,db_name):
        self.user=user
        self.password=password
        self.port=port  
        self.db_name=db_name
        self.con_str="postgresql+psycopg2://{}:{}@db:{}/{}".format(user,password,port,db_name)
        self.connection=create_engine(self.con_str)
        self.connection.connect()
        Base.metadata.create_all(self.connection)
        Session=sessionmaker(bind=self.connection)
        self.session=Session()
        

    class Customer(Base):
            __tablename__="customers"
            id=Column(Integer,primary_key=True)
            name=Column(String(50))
            surname=Column(String(50))
            age=Column(Integer)
        
        
    class Product(Base):
            __tablename__="products"
            id=Column(Integer,primary_key=True)
            name=Column(String(50))
            price=Column(Integer)
            count=Column(Integer) 