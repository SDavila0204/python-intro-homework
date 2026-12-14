import os
import requests
import matplotlib.pyplot as plt

# api base url for the REST Countries IP API
API_URL = "https://api.restcountries.com/ip/v1"


# helper to treat both missing keys and None/empty values as a fallback
def get_clean_value(mapping: dict, key: str, default="Unknown"):
    if not isinstance(mapping, dict):
        return default
    value = mapping.get(key)
    if value is None or value == "":
        return default
    return value


# str hints at string and = "" means default value is empty string
# -> dict tells us that the function will return a dictionary
# fetches the geolocation data for a given IP address using the API
def IPGeolocation(ip_address: str = "") -> dict | None:
    api_key = os.environ.get("REST_COUNTRIES_API_KEY")
    if not api_key:
        print("Warning: REST_COUNTRIES_API_KEY environment variable is not set.")

    headers = {"Authorization": f"Bearer {api_key}"}

    # appends IP to url provided by user
    # if no IP is provided it will use the default API URL
    url = f"{API_URL}/{ip_address.strip()}" if ip_address else API_URL

    # try/except block to handle errors (add more later)
    try:
        # request made without the extra params dictionary
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.JSONDecodeError as b:
        print(f"Error: {b}")
    except requests.exceptions.ConnectionError as c:
        print(f"Error: {c}")
    except requests.exceptions.Timeout as d:
        print(f"Error: {d}")
    except requests.exceptions.RequestException as a:
        print(f"Error: {a}")

    return None


# parse through IP data
# look at comments above for explanation of function signature
def parsingIPData(jsonData: dict) -> dict:
    if isinstance(jsonData, dict):
        data = jsonData.get("data", jsonData)
    else:
        data = jsonData

    # if contains a list of data, we will take the first record
    # otherwise we will take the dictionary itself
    if isinstance(data, list) and len(data) > 0:
        record = data[0]
    elif isinstance(data, dict):
        record = data
    else:
        record = {}

    # Extract fields safely using get_clean_value
    ip_address = get_clean_value(record, "ip", "Unknown")
    city = get_clean_value(record, "city", "Unknown")
    subdivision = get_clean_value(record, "subdivision", "Unknown")

    # Extract country information
    country_field = record.get("country")
    if isinstance(country_field, dict):
        country_name = get_clean_value(country_field, "name", "Unknown")
    else:
        country_name = "Unknown" if country_field is None or country_field == "" else country_field

    postal_code = get_clean_value(record, "postal_code", "N/A")
    timezone = get_clean_value(record, "timezone", "N/A")

    # Network fields
    network = record.get("network") if isinstance(record.get("network"), dict) else {}
    asn = get_clean_value(network, "asn", "N/A")
    org = get_clean_value(network, "organization", "N/A")

    # Security flags
    security = record.get("security") if isinstance(record.get("security"), dict) else {}
    is_vpn = bool(security.get("is_vpn", False))
    is_proxy = bool(security.get("is_proxy", False))
    is_tor = bool(security.get("is_tor", False))

    # return info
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
        "is_tor": is_tor,
    }


# display parsed info
def displayGeolocationInfo(parsed: dict):
    print("=============================================")
    print("           IP GEOLOCATION RESULTS")
    print("=============================================")
    print(f"IP Address    : {parsed['ip']}")
    print(f"City/Region   : {parsed['city']}, {parsed['subdivision']}")
    print(f"Country       : {parsed['country']} (Postal: {parsed['postal_code']})")
    print(f"Timezone      : {parsed['timezone']}")
    print("=============================================")
    print(f"Network (ASN) : {parsed['asn']} - {parsed['organization']}")
    print(f"Security Flags: VPN: {parsed['is_vpn']} | Proxy: {parsed['is_proxy']} | Tor: {parsed['is_tor']}")
    print("=============================================")


# plotting function to visualize the distribution of IP addresses by country
def plot_ip_countries(records: list[dict], output_file: str = "ip_country_distribution.png") -> None:
    if not records:
        print("No records available to plot.")
        return

    # count the number of occurrences of each country in the records
    country_counts: dict[str, int] = {}
    for item in records:
        country = get_clean_value(item, "country", "Unknown")
        country_counts[country] = country_counts.get(country, 0) + 1

    countries = list(country_counts.keys())
    counts = list(country_counts.values())

    # create a bar chart using matplotlib
    plt.figure(figsize=(9, 5))
    plt.bar(countries, counts, color="steelblue")

    plt.title("IP Geolocation Count by Country")
    plt.xlabel("Country")
    plt.ylabel("Number of IP Addresses")
    plt.xticks(rotation=30, ha="right")
    plt.yticks(range(0, max(counts) + 1))
    plt.tight_layout()

    plt.savefig(output_file, dpi=300)
    plt.close()
    print(f"Chart saved to {output_file}")


# main function to run the program
def main():
    records: list[dict] = []  # ADDED: stores all parsed lookup results during the session

    while True:
        # display menu
        print("\n ✮ ⋆ ˚｡𖦹 ⋆｡°✩ REST Countries IP Geolocation Tool ✮ ⋆ ˚｡𖦹 ⋆｡°✩")
        print("1. Look up a specific IP address: ")
        print("2. Generate country chart now")  # ADDED: lets you plot mid-session
        print("3. Exit (and generate country chart)")  # CHANGED: updated exit option

        choice = input("\nSelect an option (1, 2, or 3): ").strip()

        # if user chooses to look up an IP address
        if choice == "1":
            target_ip = input("\nEnter IPv4 or IPv6 address to look up: ").strip()
            if not target_ip:
                print("IP address cannot be empty.")
                continue

            # print message to user that we are querying the IP address
            print(f"Querying geolocation for {target_ip}...")
            raw_data = IPGeolocation(target_ip)
            if raw_data is not None:
                parsed = parsingIPData(raw_data)
                records.append(parsed)  # ADDED: save parsed result to session history
                displayGeolocationInfo(parsed)

        # ADDED: option to generate the chart at any time
        elif choice == "2":
            plot_ip_countries(records)

        # CHANGED: generate chart before exiting if any lookups were made
        elif choice == "3":
            if records:
                plot_ip_countries(records)
            print("\nThank you for using the IP Geolocation Tool. Goodbye ♡")
            break
        else:
            print("\nInvalid choice. Please enter '1', '2', or '3'.")


if __name__ == "__main__":
    main()
