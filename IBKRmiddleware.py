import requests
import json

class IBKRMiddleware:

    def __init__(self):
        self.base_url = "https://localhost:5000/v1/api/"

    

    # GET Account Balance
    def get_account_securities_balance(self, account_id):
        url = f"{self.base_url}/iserver/portfolio/{account_id}/summary"

        response = requests.get(url, verify=False)
        accountSummary =json.dumps(response.json(), indent=2)
        return accountSummary['availableFunds-s']
    
    def get_account_commodities_balance(self, account_id):
        url = f"{self.base_url}/iserver/portfolio/{account_id}/summary"

        response = requests.get(url, verify=False)
        accountSummary =json.dumps(response.json(), indent=2)
        return accountSummary['availableFunds-c']
    
    # GET Account Positions
    def get_account_positions(self, account_id, page=0):
        url = f"{self.base_url}/iserver/portfolio/{account_id}/positions/{page}"

        response = requests.get(url, verify=False)
        return response.json()

    # POST Contract ID Search
    def search_conid(self, symbol):
        url = f"{self.base_url}/iserver/secdef/search"
        params = {
            "symbol": symbol
        }
        data = {
            "symbol": symbol,
            "secType": "STK", # STK = Stock, FUT = Future, BOND = Bond
            "naeme": False, # Search for a company name?
        }
        response = requests.post(url, json=json.dumps(data), verify=False)
        return json.dumps(response.json(), indent=2)

    # POST Market Order
    def place_market_order(self, account_id, order_data):
        orderBody = {
            "orders": [{
                "conid": order_data['conid'],
                "orderType": "MKT",
                "side": order_data['side'],
                "quantity": order_data['quantity'],
                "tif": "DAY",
            }]
        }
        
        url = f"{self.base_url}/iserver/accounts/{account_id}/orders"

        response = requests.post(url, verify=False, json=orderBody )
        return json.dumps(response.json(), indent=2)
    
    # GET Option Chain
    def get_option_chain(self, conid):
        url = f"{self.base_url}/iserver/secdef/{account_id}/info"

        params = {
            "conid": conid,
            "secType": "OPT" # or FOP for Futures Options
            # strike
            # right # C or P 
        }

        response = requests.get(url, params=params, verify=False)
        return json.dumps(response.json(), indent=2)

    # POST Market Sell Order

    # POST Stop Order
    def place_stop_order(self, account_id, order_data):
        orderBody = {
            "orders": [{
                "conid": order_data['conid'],
                "orderType": "STP",
                "price": order_data['price'],
                "side": order_data['side'],
                "quantity": order_data['quantity'],
                "tif": "DAY",
            }]
        }

        url = f"{self.base_url}/iserver/accounts/{account_id}/orders"

        response = requests.post(url, verify=False, data=orderBody)
        return json.dumps(response.json(), indent=2)

    # POST Market Sell to Open Order

    # POST Market Buy to Close Order

    # POST Order Reply
    def order_reply(self, replyId, confirmation):
        # confirarmation = {"confirmed": True}
        url = f"{self.base_url}/iserver/reply/{replyId}"
        response = requests.post(url, verify=False, data=confirmation)
        return json.dumps(response.json(), indent=2)