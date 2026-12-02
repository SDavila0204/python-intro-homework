import sys
import os
import requests

#base url from rest countries
API_URL = "https://api.restcountries.com/countries/v5"

#gathers information for the countries from API data
def countryInfo():
    #checks key to make sure we can access the information from the API
    api_key = os.environ.get("REST_COUNTRIES_API_KEY", "")

    headers = {}
    if api_key:
        headers["authorization"] = f"Bearer {api_key}"

    #makes a request to the API and handles any potential errors
    try:
        response = requests.get(API_URL, headers = headers, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        print(f"Error!! Details: {error}")
        sys.exit(1)

    #parses the JSON response and handles any potential errors
    try:
        data = response.json()
        objects = data.get("data", {}).get("objects", [])
    except ValueError:
        print("Error!! Json parsing through API failed.")
        sys.exit(1)

    #processes data and extracts information for each country
    countries = []
    for item in objects:
        # Extract name safely
        names = item.get("names", {})
        name = names.get("common") or names.get("official", "Unknown")

        # Extract capital and handle missing data
        capitals = item.get("capitals", [])
        if capitals and isinstance(capitals, list):
            capital = capitals[0].get("name", "N/A")
        else:
            capital = "N/A"

        region = item.get("region", "N/A")
        population = item.get("population", 0)

        countries.append({
            "name": name,
            "capital": capital,
            "region": region,
            "population": population
        })
    return countries

#searches for countries by name and displays the results
def search_by_name(countries):
    term = input("Search: ").strip().lower()
    matches = [c for c in countries if term in c["name"].lower()]

    if not matches:
        print("No countries found matching search.")
        return

    for c in matches:
        pop_formatted = f"{c['population']:,}" if isinstance(c['population'], int) else c['population']
        print(f"{c['name']} — Capital: {c['capital']} | Region: {c['region']} | Population: {pop_formatted}")
    print()

#filters countries by region and displays results sorted by population
def filter_by_region(countries):
    region_input = input("Please enter region name: ").strip().lower()
    matches = [c for c in countries if c["region"].lower() == region_input]

    # If no matches are found, this informs the user
    if not matches:
        print(f"No countries found in region '{region_input}'.\n")
        return

    # Sort by population largest to smallest
    sorted_matches = sorted(matches, key=lambda x: x["population"], reverse=True)

    for c in sorted_matches:
        pop_formatted = f"{c['population']:,}" if isinstance(c['population'], int) else c['population']
        print(f"{c['name']} — Capital: {c['capital']} | Region: {c['region']} | Population: {pop_formatted}")
    print()

#main function to run the program
def main():
    print("Fetching country data from API...")
    countries = countryInfo()
    print(f"Successfully loaded {len(countries)} countries.\n")

    while True:
        print("=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip()
        print()

        if choice == "1":
            search_by_name(countries)
        elif choice == "2":
            filter_by_region(countries)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.\n")

if __name__ == "__main__":
    main()
