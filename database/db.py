import mysql.connector
def get_connection():
    connection = mysql.connector.connect(
        host = "localhost",
        port = 3306,
        user = "root",
        password = "kodkod",
        database = "store_db",
        use_pure = True
    )
    return connection

def db_action(sql,params = None):
    connection = get_connection()
    corsur = connection.cursor()
    try:
        corsur.execute(sql,params or ())
        if not sql.upper().strip().startswith("SELECT"):
            connection.commit()
        else:
            return corsur.fetchall()
        if sql.upper().strip().startswith("INSERT"):
            return corsur.lastrowid
    except (mysql.connector.errors.InternalError,mysql.connector.errors.IntegrityError,mysql.connector.errors.ProgrammingError) as error:
        return "error:", error
    finally:
        corsur.close()
        connection.close()


def create_table_products():
    db_action("""CREATE TABLE IF NOT EXISTS prodects (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description VARCHAR(255) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    quantity INT NOT NULL,
    category VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);""")

def create_product(name,description, price,quantity,category):
    return db_action(
        "INSERT INTO prodects (name, description, price, quantity, category) VALUES (%s, %s, %s,%s,%s)",
        (name,description,price,quantity,category))
 
def read_products(product_id = None):
    if not product_id:
        return db_action("SELECT * FROM prodects")
    return db_action("SELECT * FROM prodects WHERE id = %s",(product_id,))
    

def update_product(product_id:int,field,value):
    if field not in ["name","description","category","price","quantity"]:
        raise ValueError("The field dose not exist")    
    return db_action(f"UPDATE prodects SET {field} = %s WHERE id = %s",(value,product_id))

def delet_product(product_id):
    return db_action("DELETE FROM prodects WHERE id = %s",(product_id,))