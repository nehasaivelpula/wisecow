

import requests

URL = "http://localhost:4499"

def check_application():

    try:
        response = requests.get(URL, timeout=5)

        if response.status_code == 200:
            print("Application Status: UP")
            print("HTTP Status Code:", response.status_code)

        else:
            print("Application Status: DOWN")
            print("HTTP Status Code:", response.status_code)

    except requests.exceptions.RequestException as e:
        print("Application Status: DOWN")
        print("Error:", e)


check_application()
