from web3 import Web3
from eth_account import Account
import json
import os

# Connect to Sepolia testnet (you can use Infura/Alchemy RPC)
RPC_URL = "https://sepolia.infura.io/v3/YOUR_INFURA_PROJECT_ID"
web3 = Web3(Web3.HTTPProvider(RPC_URL))

if not web3.is_connected():
    raise Exception("Could not connect to Ethereum network")

# ========== Wallet Functions ==========

def create_wallet():
    """Generate a new Ethereum wallet with private/public key pair"""
    acct = Account.create()
    wallet = {
        "address": acct.address,
        "private_key": acct._private_key.hex()
    }
    with open("wallet.json", "w") as f:
        json.dump(wallet, f, indent=4)
    print(f"✅ New wallet created!\nAddress: {wallet['address']}")
    return wallet


def load_wallet():
    """Load wallet from wallet.json"""
    if not os.path.exists("wallet.json"):
        raise Exception("No wallet found! Create one first.")
    with open("wallet.json", "r") as f:
        return json.load(f)


def check_balance(address):
    """Check ETH balance of a given address"""
    balance_wei = web3.eth.get_balance(address)
    balance_eth = web3.from_wei(balance_wei, "ether")
    return balance_eth


def send_eth(sender_private_key, recipient, amount_eth):
    """Send ETH transaction"""
    sender = Account.from_key(sender_private_key)
    nonce = web3.eth.get_transaction_count(sender.address)

    # Convert ETH → Wei
    value = web3.to_wei(amount_eth, "ether")

    # Get gas fees
    gas_price = web3.eth.gas_price

    # Build transaction
    tx = {
        "nonce": nonce,
        "to": recipient,
        "value": value,
        "gas": 21000,
        "gasPrice": gas_price,
        "chainId": 11155111  # Sepolia chain ID
    }

    # Sign transaction
    signed_tx = web3.eth.account.sign_transaction(tx, sender_private_key)

    # Broadcast transaction
    tx_hash = web3.eth.send_raw_transaction(signed_tx.rawTransaction)
    print(f"🚀 Transaction sent! Hash: {web3.to_hex(tx_hash)}")
    return web3.to_hex(tx_hash)


# ========== Demo Run ==========

if __name__ == "__main__":
    print("🔹 Crypto Wallet Simulator 🔹")
    if not os.path.exists("wallet.json"):
        wallet = create_wallet()
    else:
        wallet = load_wallet()

    print(f"Your wallet address: {wallet['address']}")
    balance = check_balance(wallet['address'])
    print(f"Current Balance: {balance} ETH")

    # Example: Uncomment to send ETH
    # tx_hash = send_eth(wallet["private_key"], "0xRecipientAddressHere", 0.001)
