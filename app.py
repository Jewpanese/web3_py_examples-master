import json
from web3 import Web3

# Tutorial code goes here...
infura_url = "https://mainnet.infura.io/v3/6c1b2dcbab8f4f45950d76ad0cce8d7d"
web3 = Web3(Web3.HTTPProvider(infura_url))

print(web3.isConnected())