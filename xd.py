import json
with open("iot_logs.json", "r") as file:
    data=json.load(file)
    
with open("auth_logs.json", "r") as file:
    data1=json.load(file)

with open("fire-vpn_logs.json", "r") as file:
    data2=json.load(file)
#print(data)
def print_iot(sensor_type):
    print(f"device_id\t|\ttimestamp\t\t|\tsensor type\t|\tsensor_value\t|\t error")
    print("-"*100)
    for i in data:
        if i["sensor_type"] == sensor_type:
            print(f'{i["device_id"]}\t|\t{i["timestamp"]}\t|\t{i["sensor_type"]}\t|\t{i["sensor_value"]}\t\t|\t{i["error"]}') 

#print_iot("soil_moisture")
        
def print_auth():
    print(f"timestamp\t\t|\tusername\t|authentication status|ip_address\t|authentication method|\t reson fail\t|\tsystem")
    print("-"*150)
    for i in data1:
        if i["authentication_status"] == "failure":
            print(f'{i["timestamp"]:<24}|{i["username"]:<23}|{i["authentication_status"]:<21}|{i["ip_address"]:<17}|{i["authentication_method"]:<21}|{i["reasons_fail"]:<17}|{i["system"]}') 

#print_auth()

def print_fire():
    print(f"timestamp\t\t|source_ip\t|source_port|destination_ip\t|destination_port|action\t|protocol|\tevent_type\t|bytes transferred")
    print("-"*150)
    for i in data2:
        print(f'{i["timestamp"]:<24}|{i["source_ip"]:<15}|{i["source_port"]:<11}|{i["destination_ip"]:<19}|{i["destination_port"]:<16}|{i["action"]:<14}|{i["protocol"]:<8}|{i["event_type"]:<22}|{i["bytes_transferred"]}') 

print_fire()