# Crypto Wallet Simulator (Python)

A simple **Crypto Wallet Simulator** built with Python & [Web3.py](https://web3py.readthedocs.io/).  
This project demonstrates **key management, balance checking, and ETH transactions** on the **Ethereum Sepolia Testnet**.

---

## 🚀 Features
- Generate a new Ethereum wallet (address + private key).
- Store wallet securely in `wallet.json`.
- Load existing wallet for use.
- Check ETH balance.
- Send ETH transactions on **Sepolia Testnet**.

---

## 🛠️ Tech Stack
- **Python 3.10+**
- **Web3.py**
- **eth-account**
- **Ethereum Sepolia Testnet**

---

## 📂 Project Structure
crypto-wallet-simulator/

│── wallet.py # Main wallet code

│── wallet.json # Generated wallet file (after running)

│── README.md # Documentation


---

## ⚙️ Setup Instructions

 1. Clone Repository
```bash
git clone https://github.com/your-username/crypto-wallet-simulator.git
cd crypto-wallet-simulator
```

 2. Create Virtual Environment
```
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```
3. Install Dependencies

```
pip install -r requirements.txt
```
4. Configure RPC URL

-Get a Sepolia RPC endpoint from Infura or Alchemy

-Replace the RPC_URL in wallet.py with your endpoint.
```
RPC_URL = "https://sepolia.infura.io/v3/YOUR_INFURA_PROJECT_ID"
```
5.Run Wallet
```
python wallet.py
```
# 📊 Usage
## ✅ Create Wallet

First run will generate wallet.json:
```
{
  "address": "0xYourWalletAddress",
  "private_key": "0xYourPrivateKey"
}
```
### ⚠️ Keep your private key safe!
Never share it with anyone.

## ✅ Check Balance

The script automatically fetches your ETH balance:
```
Your wallet address: 0xYourWalletAddress
Current Balance: 0.05 ETH
```
## ✅ Send ETH

Uncomment the following line in wallet.py:
```
tx_hash = send_eth(wallet["private_key"], "0xRecipientAddressHere", 0.001)
```
# Run the script:
```
🚀 Transaction sent! Hash: 0x1234abcd5678ef90123abcd4567890ef1234567890abcd567890ef1234567
```
# Track transaction on Sepolia Etherscan.

## 📌 Future Enhancements

Support for ERC-20 tokens.

Encrypted keystore storage (instead of plain JSON).

GUI/Web dashboard with Flask + React.

Multi-account HD wallets (BIP-39/44).

## 📜 License

MIT License © 2025 Gokul A







