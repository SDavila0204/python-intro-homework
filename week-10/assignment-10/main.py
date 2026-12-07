import os
import requests

API_URL = "https://api.restcountries.com/ip/v1"

#str hints at string and = "" means default value is empty string
#-> dict tells us that the function will return a dictionary
def IPGeolocation(ip_address: str = "") -> dict | None:
    api_key = os.environ.get("REST_COUNTRIES_API_KEY")
    headers = {"Authorization": f"Bearer {api_key}"}

    #appends IP to url provided by user
    #if no IP is provided it will use the default API URL  
    url = f"{API_URL}/{ip_address.strip()}" if ip_address else API_URL

    #try/except block to handle errors (add more later)
    try:
        #request made without the extra params dictionary
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.RequestException as a:
        print(f"Error: {a}")

    except requests.exceptions.JSONDecodeError as b:
        print(f"Error: {b}")

    except requests.exceptions.ConnectionError as c:
        print(f"Error: {c}")
  
    except requests.exceptions.Timeout as d:
        print(f"Error: {d}")

    return None

#parse through IP data
#look at comments above for explanation of function signature
def parsingIPData(jsonData: dict) -> dict:
    data = jsonData.get("data", jsonData)

    #if contains a list of data, we will take the first record
    #otherwise we will take the dictionary itself
    if isinstance(data, list) and len(data) > 0:
        record = data[0]
    elif isinstance(data, dict):
        record = data
    else:
        record = {}

    # Extract fields safely using dictionary .get() methods
    ip_address = record.get("ip", "Unknown")
    city = record.get("city", "Unknown")
    subdivision = record.get("subdivision", "Unknown")

    # Extract country information
    country_field = record.get("country", "Unknown")
    country_name = country_field.get("name", "Unknown") if isinstance(country_field, dict) else country_field
    
    postal_code = record.get("postal_code", "N/A")
    timezone = record.get("timezone", "N/A")
    
    # Network fields
    network = record.get("network", {})
    asn = network.get("asn", "N/A")
    org = network.get("organization", "N/A")
    
    # Security flags
    security = record.get("security", {})
    is_vpn = security.get("is_vpn", False)
    is_proxy = security.get("is_proxy", False)
    is_tor = security.get("is_tor", False)



#return info
    return {
        "ip": ip_address,
        "city": city,
        "subdivision": subdivision,
        "country": country_name,
        "postal_code": postal_code,
        "timezone": timezone,
        "asn": asn,
        "organization": org,
        "is_vpn": is_vpn,
        "is_proxy": is_proxy,
        "is_tor": is_tor
    }


#display parsed info
def displayGeolocationInfo(parsed: dict):
    print("=============================================")
    print("           IP GEOLOCATION RESULTS")
    print("=============================================")
    print(f" IP Address   : {parsed['ip']}")
    print(f"City/Region   : {parsed['city']}, {parsed['subdivision']}")
    print(f"Country       : {parsed['country']} (Postal: {parsed['postal_code']})")
    print(f"Timezone      : {parsed['timezone']}")
    print("=============================================")
    print(f"Network (ASN) : {parsed['asn']} - {parsed['organization']}")
    print(f"Security Flags: VPN: {parsed['is_vpn']} | Proxy: {parsed['is_proxy']} | Tor: {parsed['is_tor']}")
    print("=============================================")

#main function to run the program
def main():
    while True:
        #display menu
        print("\n ✮ ⋆ ˚｡𖦹 ⋆｡°✩ REST Countries IP Geolocation Tool ✮ ⋆ ˚｡𖦹 ⋆｡°✩")
        print("1. Look up a specific IP address: ")
        print("2. Exit")
        
        choice = input("\nSelect an option (1 or 2): ").strip()

        #if user chooses to look up an IP address
        if choice == "1":
            target_ip = input("\nEnter IPv4 or IPv6 address to look up: ").strip()
            if not target_ip:
                print("IP address cannot be empty.")
                continue

            #print message to user that we are querying the IP address
            print(f"Querying geolocation for {target_ip}...")
            raw_data = IPGeolocation(target_ip)
            if raw_data:
                parsed = parsingIPData(raw_data)
                displayGeolocationInfo(parsed)
                
        elif choice == "2":
            print("\nThank you for using the IP Geolocation Tool. Goodbye ♡")
            break
        else:
            print("\nInvalid choice. Please enter either '1' or '2'.")


if __name__ == "__main__":
    main()
