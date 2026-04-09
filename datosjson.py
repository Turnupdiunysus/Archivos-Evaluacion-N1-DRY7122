import json

with open('myfile.json', 'r') as json_file:
    ourjson = json.load(json_file)

print("Access Token:", ourjson['access_token'])
print("El token expira en", ourjson['expires_in'], "segundos.")
