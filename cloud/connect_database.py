import os
import threading

import psycopg
from dotenv import load_dotenv

load_dotenv()


class Database:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:  
                    cls._instance = super().__new__(cls)
                    cls._instance._connection = None
        return cls._instance

    def get_connection(self) -> psycopg.Connection:
        if self._connection is None or self._connection.closed:
            self._connection = psycopg.connect(
                host=os.getenv("DB_HOST"),
                port=os.getenv("DB_PORT"),
                dbname=os.getenv("DB_NAME"),
                user=os.getenv("DB_USERNAME"),
                password=os.getenv("DB_PASSWORD"),
                connect_timeout=10,
            )
            print("Connected to RDS!")
            with self._connection.cursor() as cursor:
                cursor.execute("""
                            CREATE TABLE IF NOT EXISTS chat (
                                session_id SERIAL PRIMARY KEY,
                                role VARCHAR(100),
                                context VARCHAR(10000)
                            )
                        """)
                
                cursor.execute(
                            "INSERT INTO chat (role, context) VALUES (%s, %s)",
                            ("user", "Give correct answer to the question"),
                        )
                self._connection.commit()

                cursor.execute("SELECT * FROM chat")
                for user in cursor.fetchall():
                    print(user)
        return self._connection

    def close(self):
        if self._connection and not self._connection.closed:
            self._connection.close()
            self._connection = None


def get_db() -> psycopg.Connection:
    return Database().get_connection()