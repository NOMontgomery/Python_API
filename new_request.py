import requests


url = "https://jsonplaceholder.typicode.com/posts/1"
url01 = 'https://reqres.in/api/users'
response = requests.get(url)
data = response.json()
# print(f"{data}")

payload = {
    "title": "hello from Python",
    "body": "This is a test post",
    "userId": 1,

}
response_post = requests.post(url, json=payload)
print(f"Status code: {response.status_code}\n____________________\nStatus code post: {response_post.status_code}")
data_post = response_post.json()
print(f'{data_post}')