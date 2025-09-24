import requests

ETHERSCAN_API_KEY = 'YourEtherscanAPIKeyHere'  # Replace with your Etherscan API Key
ADDRESS = '0xde0b295669a9fd93d5f28d9ec85e40f4cb697bae'  # Replace with target address

def get_transactions(address, api_key, startblock=0, endblock=99999999, sort='asc'):
    url = (
        f"https://api.etherscan.io/api"
        f"?module=account"
        f"&action=txlist"
        f"&address={address}"
        f"&startblock={startblock}"
        f"&endblock={endblock}"
        f"&sort={sort}"
        f"&apikey={api_key}"
    )
    response = requests.get(url)
    data = response.json()
    if data['status'] == '1':
        return data['result']
    else:
        print("Error:", data['message'])
        return []

if __name__ == "__main__":
    txs = get_transactions(ADDRESS, ETHERSCAN_API_KEY)
    print(f"Found {len(txs)} transactions for address {ADDRESS}")
    for tx in txs[:5]:  # Print first 5 transactions as a sample
        print(f"Hash: {tx['hash']}, From: {tx['from']}, To: {tx['to']}, Value: {tx['value']} Wei")
