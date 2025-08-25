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

#this func generates a dict with values for the authentication log
def generate_logs():
    timestamp = date()
    username = fake.user_name()
    authentication_status = random.choice(["sucess", "failure"])
    ip_address = fake.ipv4()
    hostname = fake.hostname()
    authentication_method = random.choice(["password", "2FA", "SSO", "LDAP"])
    if authentication_status == "failure":
        reasons_fail = random.choice(["invaild password", "account locked"])
    else:
        reasons_fail = None
    if authentication_status == "success":
        event_type = random.choice(["login", "logout", "password_reset", "session_timeout"])
    else:
        event_type = "login"
    location = {
        "latitude": float(fake.latitude()),
        "longitude": float(fake.longitude())
    }
    session_id = random.randint(1000,9999)
    system = random.choice(["VPN", "web_app", "database"])

    return {
        "timestamp": timestamp,
        "username": username,
        "authentication_status": authentication_status,
        "ip_address": ip_address,
        "hostname" : hostname,
        "authentication_method": authentication_method,
        "reasons_fail" :reasons_fail,
        "event_type": event_type,
        "location" : location,
        "session_id": session_id,
        "system": system
    }

#this func first creates an authentication logs list with a number of logss specified by a num_logs parameter, then the logs are sorted by date in the ascending order, and at the end logs are added to the JSON file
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


write_logs_to_file("auth_logs.json",num_logs=300)