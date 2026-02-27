import requests
hub_ip = '192.168.1.191'
device1 = '12'
device2 = '20'
token = 'd920463d-8d78-4e35-b610-34216c442315'

url1 = f"http://{hub_ip}/apps/api/268/devices/{device1}?access_token={token}"
url2 = f"http://{hub_ip}/apps/api/268/devices/{device2}?access_token={token}"

r1 = requests.get(url1).json()
r2 = requests.get(url2).json()
print(r2)

if r1['attributes'][0]['currentValue'] == 'off':
        command = 'on'
        url_command = f"http://{hub_ip}/apps/api/268/devices/{device1}/{command}?access_token={token}"
        requests.get(url_command)
elif r1['attributes'][0]['currentValue'] == 'on':
        command = 'off'
        url_command = f"http://{hub_ip}/apps/api/268/devices/{device1}/{command}?access_token={token}"
        requests.get(url_command)
 
if r2['attributes']['switch'] == 'off':
        command = 'on'
        url_command = f"http://{hub_ip}/apps/api/268/devices/{device2}/{command}?access_token={token}"
        requests.get(url_command)
elif r2['attributes']['switch'] == 'on':
        command = 'off'
        url_command = f"http://{hub_ip}/apps/api/268/devices/{device2}/{command}?access_token={token}"
        requests.get(url_command)
 
