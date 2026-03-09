from database import PostgreDB

class ProductManager(PostgreDB.Product):

    def create(connection:PostgreDB,name,price,count):
        connection.session.add(PostgreDB.Product(name=name,price=price,count=count))
        connection.session.commit() 
    
    def read(connection:PostgreDB):
        for product in connection.session.query(PostgreDB.Product):
         print(str(product.id)+" "+product.name+" "+str(product.price)+" "+str(product.count)) 

    def update(connection:PostgreDB,id:PostgreDB.Product,new_name,new_price,new_count):
        for product in connection.session.query(PostgreDB.Product):
            if product.id==id:
                product.name=new_name
                product.price=new_price
                product.count=new_count
                connection.session.commit()
    
    def delete(connection:PostgreDB,id:PostgreDB.Product):
        for product in connection.session.query(PostgreDB.Product):
            if product.id==id:
                connection.session.delete(product)
                connection.session.commit()