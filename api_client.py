import requests

BASE_URL = "https://date.nager.at/api/v3"


def get_public_holidays(year, country_code):
    url = f"{BASE_URL}/PublicHolidays/{year}/{country_code}"

    try:
        response = requests.get(url, timeout=10)

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        print("The request timed out. Please try again.")
        return []

    except requests.exceptions.ConnectionError:
        print("Please check your internet connection.")
        return []

    except requests.exceptions.RequestException as error:
        print(f"Unable to retrieve public holidays: {error}")
        return []