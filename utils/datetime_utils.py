from datetime import datetime

def br_to_mysql(data_br: str) -> str:
    """
    Converte 'DD/MM/AAAA HH:MM' → 'YYYY-MM-DD HH:MM:SS'
    """
    dt = datetime.strptime(data_br, "%d/%m/%Y %H:%M")
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def mysql_to_br(data_mysql: str) -> str:
    """
    Converte 'YYYY-MM-DD HH:MM:SS' → 'DD/MM/AAAA HH:MM'
    """
    dt = datetime.strptime(str(data_mysql), "%Y-%m-%d %H:%M:%S")
    return dt.strftime("%d/%m/%Y %H:%M")
