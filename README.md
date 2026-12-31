# pybit for Bybit EU

Python 3.10+ connector for the [Bybit EU V5 API](https://bybit-eu.github.io/docs-eu/).
Install from this checkout with `python -m pip install .`.

```python
from pybit.unified_trading import HTTP

session = HTTP(testnet=True)
print(session.get_orderbook(category="spot", symbol="BTCUSDC"))
```

Run the [HTTP quickstart](examples/http_example_quickstart.py) with
`python examples/http_example_quickstart.py`. It queries the Testnet order book
without credentials. To also query your unified USDC balance, set both
`BYBIT_EU_TESTNET_API_KEY` and `BYBIT_EU_TESTNET_API_SECRET`.

The REST client defaults to `api.bybit.eu`; `testnet=True` selects
`api-testnet.bybit.eu`. Pass `api_key` and `api_secret` for signed
requests and set `rsa_authentication=True` for RSA credentials. Method names
and keyword arguments follow the reference SDK and the EU API documentation.
The [endpoint list](tests/eu_rest_endpoints.tsv) maps REST methods to the
116 routes currently exposed by the SDK.

```python
from pybit.unified_trading import WebSocket

stream = WebSocket(channel_type="spot", testnet=True)
stream.trade_stream(symbol="BTCUSDC", callback=print)
# Keep the process running to receive messages. Call stream.exit() when done.
```

WebSocket connections default to `stream.bybit.eu`, or
`stream-testnet.bybit.eu` when `testnet=True`. Use `spot` or `linear`
for market data, `private` with credentials for account streams, and
`WebSocketTrading` with credentials for individual or batch order entry.
The private and trading connections accept `max_active_time` (for example,
`"1m"`). Private subscriptions and order entry raise
`UnauthorizedExceptionError` until the server acknowledges authentication
(`client.auth` becomes true). Existing private subscriptions resume after
a successful authentication on reconnect.

See the [changelog](CHANGELOG.md) for version history.

Run the offline tests with `python -m unittest discover -s tests -v`.

Public subscription calls fail immediately if the connection is closed.
During a connection attempt they wait at most `subscription_timeout` seconds
(default: 10). For unacknowledged trading requests, a disconnect calls the
optional `error_callback` with `outcomeUnknown=True` and `retCode=None`.
Keep your own order link ID and query order status before retrying.
