import os
import requests

API_URL = "https://api.restcountries.com/ip/v1"

def IPGeolocation(ip_address: str = "") -> dict:
    api_key = os.environ.get("REST_COUNTRIES_API_KEY")
    headers = {"Authorization": f"Bearer {api_key}"}

    #appends IP to url provided by user
    #if no IP is provided it will use the default API URL  
    url = f"{API_URL}/{ip_address.strip()}" if ip_address else API_URL

    #try/except block to handle errors (add more later)
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return {}
    except requests.exceptions.JSONDecodeError:
        print("Error: Unable to decode JSON response.")
        return {}
    except requests.exceptions.ConnectionError:
        print("Error: Connection error occurred.")
        return {}
    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
        return {}

#parse through IP data


#extract location info



#return info


#display parsed info



#main function to run script
