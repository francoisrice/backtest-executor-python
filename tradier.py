import requests

class TradierMiddleware:
    def __init__(self, token):
        self.token = token
        self.base_url = 'https://api.tradier.com/v1'

    def login(self):
        # Authenthenticate and Authorize using the OAuth2.0 flow
        pass

    def get_authorization_code(self, client_id):
        # GET /v1/oauth/authorize
        #
        # /v1/oauth/authorize?client_id={clientId}&scope={scopes}&state={state}
        url = f'{self.base_url}/oauth/authorize'

        scope = 'read,write,trade,market,stream'

        response = requests.get(url, params={
            'client_id': client_id,
            'scope': scope,
            'state': 'xyz' 
        })
        return response.url  # Redirect user to this URL to authorize the app

    def get_access_token(self, authorization_code):
        # POST /v1/oauth/token
        pass


    def equity_order(self, account_id, order_data):

        # POST /v1/accounts/{account_id}/orders
        url = f'{self.base_url}/accounts/{account_id}/orders'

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