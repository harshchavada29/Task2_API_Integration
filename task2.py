# ==========================================
# Task 2 - API Integration & JSON Handling
# ==========================================

# Import requests module
import requests

# API URL
url = "https://jsonplaceholder.typicode.com/users"

try:
    # Send GET request to API
    response = requests.get(url)

    # Check if request was successful
    response.raise_for_status()

    # Convert JSON response into Python data
    users = response.json()

    print("API Data Fetched Successfully\n")

    # --------------------------------------
    # Display User Information
    # --------------------------------------

    for user in users:

        print("Name :", user["name"])
        print("Email:", user["email"])
        print("City :", user["address"]["city"])
        print("-" * 40)

    # --------------------------------------
    # Search / Filtering Logic
    # --------------------------------------

    print("\nUsers From South Christy:\n")

    found = False

    for user in users:

        if user["address"]["city"] == "South Christy":

            print(user["name"])
            print(user["email"])
            print("-" * 30)

            found = True

    if not found:
        print("No users found.")

# --------------------------------------
# Error Handling
# --------------------------------------

except requests.exceptions.HTTPError:
    print("HTTP Error Occurred.")

except requests.exceptions.ConnectionError:
    print("Connection Error.")

except requests.exceptions.Timeout:
    print("Request Timed Out.")

except requests.exceptions.RequestException as e:
    print("API Request Failed:", e)

except Exception as e:
    print("Some Error Occurred:", e)