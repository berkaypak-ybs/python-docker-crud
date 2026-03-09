from models.customer import CustomerManager
from models.product import ProductManager
from models.database import PostgreDB
import os

while True:
    user=os.getenv("user")
    password=os.getenv("password")
    db_name=os.getenv("db_name")
    port=os.getenv("port")
    connection=PostgreDB(user,password,port,db_name)


    print("\t---------Select Table--------------\t\n1-Customer\n2-Product\nQ-Çıkış")
    table=str(input()).upper()
    if table=="Q" or (table!= "1" and table!="2"):
        break

    print("\t---------Select Operation-----------\t\n1-Create\n2-Read\n3-Update\n4-Delete\nQ-Çıkış")
    operation=str(input()).upper()
    if operation=="Q" or (operation!= "1" and operation!="2" and operation!="3" and operation!="4" ):
        break



    if table=="1" and operation=="1":
        name=str(input("name :"))
        surname=str(input("surname :"))
        age=int(input("age :"))
        CustomerManager.create(connection,name,surname,age)
        print("Successfully")

    elif table=="1" and operation=="2":
        CustomerManager.read(connection)
    
    elif table=="1" and operation=="3":
        id=int(input("id :"))
        new_name=str(input("new name :"))
        new_surname=str(input("new surname :"))
        new_age=int(input("new age :"))
        CustomerManager.update(connection,id,new_name,new_surname,new_age)
        print("Successfully")
            
    elif table=="1" and operation=="4":
        id=int(input("id :"))
        CustomerManager.delete(connection,id)
        print("Successfully")




    elif table=="2" and operation=="1":
        name=str(input("name :"))
        price=int(input("price :"))
        count=int(input("count :"))
        ProductManager.create(connection,name,price,count)
        print("Successfuly")

    elif table=="2" and operation=="2":
        ProductManager.read(connection)
        print("Successfully")
    
    elif table=="2" and operation=="3":
        id=int(input("id :"))
        new_name=str(input("new name :"))
        new_price=int(input("new price :"))
        new_count=int(input("new count :"))
        ProductManager.update(connection,id,new_name,new_price,new_count)
        print("Successfully")
    
    elif table=="2" and operation=="4":
         id=int(input("id :"))
         ProductManager.delete(connection,id)
         print("Successfully")