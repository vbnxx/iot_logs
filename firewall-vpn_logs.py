#this python script 
from faker import Faker
import json
from datetime import datetime
import random
import pandas as pd

fake = Faker()

#this func creates a list with a date range incremented by 1 hour
def date():
    start_date = datetime.strptime("2024-10-17 00:00:00", "%Y-%m-%d %H:%M:%S")
    end_date = datetime.strptime("2024-10-24 00:00:00", "%Y-%m-%d %H:%M:%S")

    H = 'h'

    date_list = pd.date_range(start_date, end_date, freq=H)
    date = random.choice(date_list).isoformat()
    return date

#this func generates a dict with values for the firewall/vpn log
def generate_logs():
    timestamp = date()
    sourceIP = fake.ipv4()
    sourcePort = random.randint(1024, 65535)
    destinationIP =fake.ipv4()
    destinationPort = random.randint(1,1024)
    action = random.choice(["allowed", "blocked"])
    protocol = random.choice(["TCP", "UDP", "ICMP"])
    event_type = random.choice(["connection_attempt", "data_transfer", "authentication"])
    bytes_transferred = random.randint(0,10000)
    if event_type == "authentication":
        username = fake.user_name()
    else:
        username = None

    return {
        "timestamp": timestamp,
        "source_ip": sourceIP,
        "source_port": sourcePort,
        "destination_ip": destinationIP,
        "destination_port": destinationPort,
        "action": action,
        "protocol": protocol,
        "event_type": event_type,
        "bytes_transferred": bytes_transferred,
        "username": username
    }

#this func first creates a firewall/vpn logs list with a number of logss specified by a num_logs parameter, then the logs are sorted by date in the ascending order, and at the end logs are added to the JSON file
def write_logs_to_file(filename, num_logs=100):
    with open(filename, "w") as file:
        tab = []
        for i in range(num_logs):
            log_entry = generate_logs()
            tab.append(log_entry)
        sorted_date = sorted(tab, key=lambda x: datetime.strptime(x['timestamp'], "%Y-%m-%dT%H:%M:%S"))
        file.write('[')
        for i in range(len(sorted_date)):
            if i != len(sorted_date)-1:
                file.write(json.dumps(sorted_date[i]) + ',\n')
            else:
                file.write(json.dumps(sorted_date[i]) + '\n')
        file.write("]")

write_logs_to_file("fire-vpn_logs.json", num_logs=300)