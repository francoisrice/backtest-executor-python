import requests

class PolygonMiddleware:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = 'https://api.polygon.io/v1'

    def get_ticker(self, symbol):
        url = f'{self.base_url}/last_quote/stocks/{symbol}'
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Accept': 'application/json'
        }
        response = requests.get(url, headers=headers)
        return response.json()
