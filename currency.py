import requests

def get_gbp_to_lkr_rate():
    url="https://open.er-api.com/v6/latest/GBP"

    try:
        response=requests.get(url,timeout=10)
        response.raise_for_status()

        data=response.json()
        return data["rates"]["LKR"]
    
    except requests.exceptions.RequestException as error:
        print(f"Could not fetch currency rate: {error}")
        return None

    response.raise_for_status()

    data=response.json()
    return data["rates"]["LKR"]
