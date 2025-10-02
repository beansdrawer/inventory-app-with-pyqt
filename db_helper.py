import pymysql

DB_CONFIG = dict(
    host="localhost",
    user="root",
    password="1234",
    database="products",
    charset="utf8"
)

class DB:
    def __init__(self, **config):
        self.config = config

    def connect(self):
        return pymysql.connect(**self.config)
    
    def fetch_items(self):
        sql = "SELECT * FROM hotdogs ORDER BY id"
        with self.connect() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)
                return cur.fetchall() 

    def insert_items(self, name, price, inventory) :
        sql = "INSERT INTO hotdogs (name, price, inventory) VALUES (%s, %s, %s)"
        with self.connect() as conn:
            try:
                with conn.cursor() as cur:
                    cur.execute(sql, (name, price, inventory))
                conn.commit()
                return True
            except Exception as e:
                print(e)
                conn.rollback()
                return False
    
    def update_items(self, id, name, price, inventory) :
        sql = "UPDATE hotdogs SET name=%s, price=%s, inventory=%s WHERE id=%s"
        with self.connect() as conn:
            try:
                with conn.cursor() as cur:
                    cur.execute(sql, (name, price, inventory, id))
                conn.commit()
                return True
            except Exception as e:
                print(e)
                conn.rollback()
                return False
    
    def delete_items(self, id) :
        sql = "DELETE FROM hotdogs WHERE id=%s"
        with self.connect() as conn:
            try:
                with conn.cursor() as cur:
                    cur.execute(sql, (id,))
                conn.commit()
                return True
            except Exception as e:
                print(e)
                conn.rollback()
                return False
