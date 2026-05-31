import requests

# 1. URL Config
url = "https://jsonplaceholder.typicode.com/posts/1"

# 2. Send Request & Get JSON
response = requests.get(url)
data = response.json()

# 3. Validate Status Code (Is it 200?)
print("Test: Status Code")
assert response.status_code == 200, "Status Code Failed"
print("-> Pass")

# 4. Validate JSON Data (Does 'title' exist?)
print("Test: JSON Data")
assert "title" in data, "Key 'title' not found"
print("-> Pass")

# 5. Report
print("\nAll tests passed!")