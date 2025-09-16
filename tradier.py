import requests

# What are the calls we need to make?

# 1. Place an equity order
#     POST /v1/accounts/{account_id}/orders
# 2. Get account balances - Websocket
#     GET /v1/accounts/{account_id}/balances
# 3. Get account positions - Websocket
#     GET /v1/accounts/{account_id}/positions





class TradierMiddleware:
    def __init__(self, token):
        self.token = token
        self.base_url = 'https://api.tradier.com/v1'

    def equity_order(self, account_id, order_data):

        # POST /v1/accounts/{account_id}/orders
        url = f'{self.base_url}/accounts/{account_id}/orders'

        # order_data = {
        #     "class": "equity",
        #     "symbol": box['symbol'],
        #     "side": order_data['side'], # buy, buy_to_cover, sell, sell_short
        #     "quantity": box['quantity'],
        #     "type": "market",
        #     "duration": "day",
        # }

        headers = {
            'Authorization': f'Bearer {self.token}',
            'Accept': 'application/json'
        }
        response = requests.post(url, data=order_data, headers=headers)
        return response.json()
    
    def get_account_balances(self, account_id):
        # GET /v1/accounts/{account_id}/balances
        url = f'{self.base_url}/accounts/{account_id}/balances'
        headers = {
            'Authorization': f'Bearer {self.token}',
            'Accept': 'application/json'
        }
        response = requests.get(url, headers=headers)
        return response.json()
    
    def get_account_positions(self, account_id):
        # GET /v1/accounts/{account_id}/positions
        url = f'{self.base_url}/accounts/{account_id}/positions'
        headers = {
            'Authorization': f'Bearer {self.token}',
            'Accept': 'application/json'
        }
        response = requests.get(url, headers=headers)
        return response.json()