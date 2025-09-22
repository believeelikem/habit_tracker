import  requests
import datetime


user_name = "elikem"
token = "ijgcsrhd fcgfdxff"

endpoint = "https://pixe.la/v1/users"
user_params = {
    "token":token,
    "username":user_name,
    "agreeTermsOfService":"yes",
    "notMinor":"yes"
}

response = requests.post(endpoint,json=user_params)
# print(response.text)

graph_params = {
    "id":"graph-2",
    "name":"graph-name",
    "unit":"Km",
    "type":"float",
    "color":"shibafu"
}
graph_end_point = f"{endpoint}/{user_name}/graphs"
headers = {
    "X-USER-TOKEN":token
}

r = requests.post(graph_end_point,json=graph_params,headers=headers)

# print(r.text)

today = datetime.datetime.now()
# print(today.strftime("%Y%m%d"))

pixel_params = {
    "date":today.strftime("%Y%m%d"),
    "quantity":"10.23",

}

r2 = requests.post(f"{endpoint}/{user_name}/graphs/graph-2",json=pixel_params,headers=headers)

# print(r2.text)

new_pixel_params = {
    "quantity":"12.50",
}
new_pixel_endpoint = f"{endpoint}/{user_name}/graphs/graph-2/{today.strftime('%Y%m%d')}"
print(new_pixel_endpoint)

r3 = requests.put(new_pixel_endpoint,json=new_pixel_params,headers=headers)

print(r3.text)