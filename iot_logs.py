from faker import Faker
import json
from datetime import datetime
import random
import pandas as pd

#initialize faker
fake = Faker()

#this func creates a list with a date range incremented by 1 hour
def date():
    start_date = datetime.strptime("2024-10-17 00:00:00", "%Y-%m-%d %H:%M:%S")
    end_date = datetime.strptime("2024-10-19 00:00:00", "%Y-%m-%d %H:%M:%S")
    H = 'h'
    date_list = pd.date_range(start_date, end_date, freq=H)
    date = random.choice(date_list).isoformat()
    return date

#this func generates a dict with values for the IoT log
def generate_logs():
    #describe IoT specification
    device_id = f"device_{random.randint(1000,9999)}"
    timestamp = date()
    types = ["temperature", "humidity", "soil_moisture"]
    sensor_type = random.choice(types)
    error = None
    #generate sensor value based on sensor type: 
    if sensor_type == "temperature":
        sensor_value = round(random.uniform(14,30),2) #value in celcius
        if sensor_value< 18 or sensor_value>24:
            error = True
    elif sensor_type == "humidity":
        sensor_value = round(random.uniform(65,90),2) #value in %
        if sensor_value< 75 or sensor_value>85:
            error = True
    else:
        sensor_value = round(random.uniform(0,100),0) #value in kPA
        if sensor_value>60:
            error = True

    location = {
        "latitude": float(fake.latitude()),
        "longitude": float(fake.longitude())
    }

    return {
        "device_id": device_id,
        "timestamp": timestamp,
        "sensor_type": sensor_type,
        "sensor_value": sensor_value,
        "location": location,
        "error": error
    }

#this func first creates a IoT logs list with a number of logss specified by a num_logs parameter, then the logs are sorted by date in the ascending order, and at the end logs are added to the JSON file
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


        
write_logs_to_file("iot_logs.json", num_logs=500)
