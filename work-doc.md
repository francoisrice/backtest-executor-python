# Work Doc

# Procedure

- Connect to Tradier
- Consolidate Tradier connection to a single middleware file
- [x] Send Market orders to Tradier
- Abstract function for Liquidation orders using Market orders function
- Pull available funds from Tradier
- Attach to funds updates from Tradier (via websocket)
- Pull real-time datafeed for market data (polygon.io)
- Create Portfolio algorithm Class/Structure
  - PortfolioAlgo.py
  - TradingAlgo.py
- Implement PortfolioAlgo for equal weighting and TradingAlgo for 'Incredible Leverage'
  - Pull historical data to validate 'Incredible Leverage'
- Instantiate docker container when Portfolio1 is created/run
  - How to pause/stop/update portfolio containers?
    - Stop = Kill container; maintain state outside container
    - Pause = Feature Flag; If true, abstract order creation; Send to paper trade?
    - Update = Redeploy, while maintaining state; State maintained by external containers/service
- Portfolio1 cluster creates and runs with instances of Algo1, Algo2, ...
- Use a Hashicorp Vault (and Terraform) to build my cluster

# Other

- Store price data for tests and backtests
