from web3 import Web3

# Tutorial code goes here...
ganache_url = "http://127.0.0.1:7545"
web3 = Web3(Web3.HTTPProvider(ganache_url))

account_1 = "0x973e13f68FEeA355eF9e93462091e537879184FB"
account_2 = "0x20a03ACB769fC67f8a55B76F5B3f79B076Ca5D82"

private_key = "027ee646aede804dbd81ae4d046450cb88016315bb78dbb0f42823e585221ae6"

nonce = web3.eth.getTransactionCount(account_1)

tx = {
    'nonce': nonce,
    'to': account_2,
    'value': web3.toWei(1, 'ether'),
    'gas': 2000000,
    'gasPrice': web3.toWei('50', 'gwei')
}


signed_tx = web3.eth.account.signTransaction(tx, private_key)
tx_hash = web3.eth.sendRawTransaction(signed_tx.rawTransaction)
print(web3.toHex(tx_hash))


