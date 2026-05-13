import pandas as pd
import requests
import time


# def call_api(token, type, limit):
def call_api():

    token = 'BQARedp677ufDTiDMS2po7L_OcY0wknMqJl_BhnzzYtLrmhBuIJP-jhZbun4xudApeCmcWIWk0QeAX8ewM1QlbGr3JdEM7EzEQa3acW5AHSDIkMkbDWKumgs9KuLgUoaQvSOPGLU5l1GHOgkHKpIVWam1XzG-pl28szLxzLzs-15btRbRXIc_JOLGwKIW5oisNPYEpxuyb1aC4ycEI2oH7359QFCRAxKKfZSqBsSEqVcMYKFj3IH-Fj5ax9sBaRWvbEP5lAeIQ3B6w'

    results = []
    base_url = 'https://api.spotify.com/v1/me/top/'

    endpoint = f'{base_url}tracks?limit=10'
    # endpoint = f'{base_url}{type}?limit={limit}'
    headers = {
    'Authorization': f'Bearer {token}'
    }

    while endpoint is not None:
        try:
            response = requests.get(endpoint, headers=headers)
            if response.status_code == 429:
                retry_after = int(response.headers['Retry-After'])
                print(f"Rate limit exceeded, trying again in {retry_after} seconds")
                time.sleep(retry_after)
                continue
            else:
                response.raise_for_status()
            data = response.json()
            results.extend(data['items'])
            endpoint = data['next']
            time.sleep(0.1)
        except requests.exceptions.HTTPError as e:
            exit(f"API call failed: {e}")
        except requests.exceptions.RequestException as e:
            exit(f"Network error during API call: {e}")

    print(results)


if __name__ == "__main__":
    call_api()
