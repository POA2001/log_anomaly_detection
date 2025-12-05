import random
import faker
from datetime import datetime, timedelta
from constant import Constant
def generate_date_time(start_date: datetime, end_date: datetime, nbre_logs:int ) -> list[datetime]:
    """
        generer des logs sur une periode donnée
    """
    timestamps = []
    total_seconds = (end_date - start_date).total_seconds()
    for _ in range(nbre_logs):
        random_offset = random.random() * total_seconds
        timestamp = start_date + timedelta(seconds=random_offset)
        timestamps.append(timestamp)
    timestamps.sort()
    return timestamps


def generate_anomaly_intervals(number_of_anomaly_intervals: int, number_of_logs: int, min_number_of_anomaly_per_intervals: int, max_number_of_anomaly_per_intervals: int, anomaly_types: list[str]) ->list[dict[str, int]]:
    """intervalles anomaly"""
    intervals =[]
    for _ in range(number_of_anomaly_intervals):
        start_idx = random.randint(0, number_of_logs - max_number_of_anomaly_per_intervals )
        nbre_anomaly = random.randint(min_number_of_anomaly_per_intervals, max_number_of_anomaly_per_intervals )
        end_idx = min(start_idx + nbre_anomaly, number_of_logs - 1)
        intervals.append({
            "start_idx": start_idx,
            "end_idx": end_idx,
            "type": random.choice(anomaly_types)

        })
    return intervals

def generate_logs_dataset(start_date: datetime, end_date: datetime, number_of_anomaly_intervals: int, number_of_logs: int, min_number_of_anomaly_per_intervals: int, max_number_of_anomaly_per_intervals: int, http_error_list: list[str], logs_dataset_file_name: str, number_of_anomaly_ips: int, http_methods: list[str], http_normal_codes: list[str], http_error_codes:dict[str, list[str]], api_end_points: list[str]):
    """generer les logs contenant des anomalies"""
    fake= faker.Faker()
    anomaly_ips = [fake.ipv4() for _ in range(number_of_anomaly_ips)]
    timestamps = generate_date_time(start_date=start_date, end_date=end_date, nbre_logs=number_of_logs)
    anomaly_types = http_error_list.copy()
    anomaly_types.append("mixed errors")
    anomaly_intervals = generate_anomaly_intervals( number_of_anomaly_intervals = number_of_anomaly_intervals, number_of_logs=number_of_logs,min_number_of_anomaly_per_intervals= min_number_of_anomaly_per_intervals, max_number_of_anomaly_per_intervals = max_number_of_anomaly_per_intervals,
     anomaly_types=anomaly_types)
    with open (logs_dataset_file_name, "w") as file:
        file.write("timestamp, user_ip,method,status_code,end_point,response_time\n")
        for i in range (number_of_logs):
            timestamp = timestamps[i]
            user_ip = fake.ipv4()
            method = random.choice(http_methods)
            status_code= random.choice(http_normal_codes)
            end_points= random.choice(api_end_points)
            response_time= random.randint(10, 300)
            for interval in anomaly_intervals:
                if interval["start_idx"] <= 1 <= interval["end_idx"]:
                    if interval["type"] == "server_errors":
                        status_code = random.choice(http_error_codes["servers_errors"])
                    elif interval["type"] == "client_errors":
                        status_code = random.choice(http_error_codes["client_errors"])
                    elif interval["type"] == "timeout":
                        status_code = random.choice(http_error_codes["timeout_errors"])
                        response_time = random.randint(1000, 5000)
                    else :
                        status_code= random.choice(http_error_codes.values())[0]
                        response_time = random.randint(1000, 5000)
            file.write(f"{timestamp},{user_ip},{method},{status_code},{end_points},{response_time}\n")
    print(f"[OK] Le fichier '{logs_dataset_file_name}' a été généré avec {number_of_logs} logs et {number_of_anomaly_intervals} plage d'anomalies " )
if __name__ == "__main__":
    generate_logs_dataset(
        start_date=Constant.LOGS_START_DATE,
        end_date=Constant.LOGS_END_DATE,
        number_of_anomaly_intervals=Constant.NUMBER_OF_ANOMALY_INTERVALS,
        number_of_logs=Constant.NUMBERS_LOGS,
        min_number_of_anomaly_per_intervals= Constant.MIN_NUMBER_OF_ANOMALY_PER_INTERVALS,
        max_number_of_anomaly_per_intervals= Constant.MAX_NUMBER_OF_ANOMALY_PER_INTERVALS,
        http_error_list = list (Constant.HTTP_ERROR_CODES.keys()),
        number_of_anomaly_ips= Constant.NUMBER_ANOMALY_IPS,
        logs_dataset_file_name = Constant.LOGS_DATASET_FILE_NAME,
        http_methods= Constant.HTTP_METHODS,
        http_normal_codes=Constant.HTTP_NORMALS_CODES,
        http_error_codes = Constant.HTTP_ERROR_CODES,
        api_end_points= Constant.API_ENDPOINTS
    )