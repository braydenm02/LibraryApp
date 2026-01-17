import sqlite3

class RestServerDB: 
    
    def __init__(self, db_file, error_log=None):
        self.db_file = db_file
        self.connection = None
        self.error_log = error_log

    def __enter__(self):
        self.connection = sqlite3.connect(self.db_file)
        return self.connection

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.connection:
            self.connection.close()
            
    def ini_set(self, key, value):
        self.__dict__[key] = value
    
    def EXEC_SQL(self, query, params=None):
        self.__enter__()
        with self as conn:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            conn.commit()

        self.__exit__(None, None, None)
    
    def GET_SQL(self, query, params=None):
        self.__enter__()
        with self as conn:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            return cursor.fetchall()
        self.__exit__(None, None, None)
    
    def EXEC_SQL_ID(self, query, params=None):
        self.__enter__()
        with self as conn:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            conn.commit()
            return cursor.lastrowid
        self.__exit__(None, None, None)

    def log_error(self, error_message):
        if self.error_log:
            with open(self.error_log, "a") as f:
                f.write(error_message + "\n")
