"""Query Bybit EU Testnet market data and, optionally, wallet balances."""

import os

from pybit.unified_trading import HTTP


def main():
    api_key = os.environ.get("BYBIT_EU_TESTNET_API_KEY")
    api_secret = os.environ.get("BYBIT_EU_TESTNET_API_SECRET")
    if bool(api_key) != bool(api_secret):
        raise SystemExit(
            "Set both BYBIT_EU_TESTNET_API_KEY and BYBIT_EU_TESTNET_API_SECRET "
            "for a signed query, or leave both unset."
        )

    session = HTTP(testnet=True, api_key=api_key, api_secret=api_secret)
    print(session.get_orderbook(category="spot", symbol="BTCUSDC", limit=1))

    if api_key:
        print(session.get_wallet_balance(accountType="UNIFIED", coin="USDC"))


if __name__ == "__main__":
    main()
