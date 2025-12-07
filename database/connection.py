import mysql.connector
from mysql.connector import pooling
from database.config_template import DB_CONFIG
import logging

logger = logging.getLogger("sghss_vida_plus.db")
logger.setLevel(logging.INFO)
fh = logging.FileHandler("sghss_vida_plus_db.log")
formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
fh.setFormatter(formatter)
logger.addHandler(fh)

_pool = None

def get_pool():
    global _pool
    if _pool is None:
        _pool = pooling.MySQLConnectionPool(
            pool_name=DB_CONFIG.get("pool_name", "sghss_pool"),
            pool_size=DB_CONFIG.get("pool_size", 5),
            host=DB_CONFIG.get("host", "localhost"),
            port=DB_CONFIG.get("port", 3306),
            user=DB_CONFIG.get("user"),
            password=DB_CONFIG.get("password"),
            database=DB_CONFIG.get("database"),
            charset="utf8mb4",
            use_unicode=True
        )
        logger.info("MySQL pool criado")
    return _pool

def conectar():
    pool = get_pool()
    conexao = pool.get_connection()
    return conexao
