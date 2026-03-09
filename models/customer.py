from database import PostgreDB

class CustomerManager(PostgreDB.Customer):

    def create(connection:PostgreDB,name,surname,age):
        connection.session.add(PostgreDB.Customer(name=name,surname=surname,age=age))
        connection.session.commit()

    def read(connection:PostgreDB):
        for customer in connection.session.query(PostgreDB.Customer):
         print(str(customer.id)+" "+customer.name+" "+customer.surname+" "+str(customer.age))

    def update(connection:PostgreDB,id:PostgreDB.Customer,new_name,new_surname,new_age):
        for customer in connection.session.query(PostgreDB.Customer):
            if customer.id==id:
                customer.name=new_name
                customer.surname=new_surname
                customer.age=new_age
                connection.session.commit()
    
    def delete(connection:PostgreDB,id:PostgreDB.Customer):
        for customer in connection.session.query(PostgreDB.Customer):
            if customer.id==id:
                connection.session.delete(customer)
                connection.session.commit()