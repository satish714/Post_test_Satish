import requests
import json

try:
    response = requests.get("https://jsonplaceholder.typicode.com/users")

    if response.status_code == 200:
        users = response.json()

        for user in users:
            print("Name :", user["name"])
            print("Email:", user["email"])
            print("Phone:", user["phone"])
            print()

        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)

        print("Total Users:", len(users))

    else:
        print("Failed! Status Code:", response.status_code)

except Exception as e:
    print("Error:", e)