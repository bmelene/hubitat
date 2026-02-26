import requests
hub_ip = '192.168.1.107'
device = '16'
token = 'ecfd6de8-bf0e-495a-a7aa-591e71981d47'

url = 'http://' + hub_ip + '/apps/api/268/devices/' + device + '?access_token=' + token
req = requests.get(url).json()['attributes']
for i in req:
	if i['name'] == 'pressure':
		pression = i['currentValue']
print("Pression (mBar): " + str(pression))
