import requests

url = "http://your-domain.com/api/records/"
headers = {
    "Authorization": "Token YOUR_TOKEN_HERE"
}

params = {
    "employee_id": "123", 
    "work_date": "2025-12-01"
}

response = requests.get(url, headers=headers, params=params)

print(response.status_code)
print(response.json()) 
