from datetime import datetime
class Constant:
    LOGS_START_DATE: datetime = datetime(year=2025, month=1, day=1, hour=0, minute=0, second=0)
    LOGS_END_DATE: datetime = datetime(year=2026, month=1, day=1, hour=0, minute=0, second=0)
    NUMBERS_LOGS = 1000000
    HTTP_METHODS: list[str] =["GET", "POST", "PUT", "DELETE"]
    API_ENDPOINTS: list[str] =["/users", "/admin", "login", "/data","/metrics"]
    HTTP_NORMALS_CODES: list[str] =["200", "201", "204"]
    HTTP_ERROR_CODES: dict [str, list[str]] = {
        "servers_errors": ["500", "502", "503"],
        "clients_errors": ["400", "401", "403", "404"],
        "timeout_errors": ["408", "504"],
    }
    NUMBER_OF_ANOMALY_INTERVALS: int = 5
    MIN_NUMBER_OF_ANOMALY_PER_INTERVALS: int = 500
    MAX_NUMBER_OF_ANOMALY_PER_INTERVALS: int = 1000
    NUMBER_ANOMALY_IPS: int = 15
    LOGS_DATASET_FILE_NAME: str = "DATA/logs_dataset.csv"
