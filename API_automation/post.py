import requests

#import request library in py is for testing apis.
#body_var is the payload
#header is those values that we are giving along with body of api
#POST (200) is used to create new data in server. Success if it is then we have 200 code msg
#in url variable, we are using request with post method and passing http,header & Body.
header_var = {
    "accept": "text/plain",
    "Content-Type" : "application/json"
}

body_var ={
    "id": 3627,
    "title": "string",
    "dueDate": "2025-09-05T18:09:15.919Z",
    "completed": True
}

url = requests.post("https://fakerestapi.azurewebsites.net/api/v1/Activities", 
                    headers=header_var, 
                    json=body_var)

print(url.status_code)
print(url.json())
print(body_var["id"])

assert url.status_code == 200
assert body_var["id"] == 3627 , "assertion fails"
