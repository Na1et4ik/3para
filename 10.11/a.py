import requests

url='https://httpbin.org/post'
payload_json={'title': 'foo', 'body': 'bar', 'userId':18}
response=requests.post(url, json=payload_json)
print(f"responce text: {response.text}")

payload_form={'username': 'admin', 'password': 'secret'}
response2=requests.post(url, data=payload_form)
print(f"responce text: {response2.text}")
