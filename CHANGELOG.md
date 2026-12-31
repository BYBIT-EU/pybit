# Changelog

## [0.1.0] - Unreleased

### New Methods

- Initial Bybit EU V5 SDK with 116 REST methods for market data, trading, positions, accounts, assets, users, spot margin, and strategies. See the [REST endpoint list](tests/eu_rest_endpoints.tsv).
- `WebSocket`: 4 public streams (order book, trades, tickers, and klines) and 4 private streams (positions, executions, orders, and wallet).
- `WebSocketTrading`: place, amend, and cancel individual or batch orders.

### Changes

- Default to Bybit EU mainnet for HTTP and WebSocket. Use `testnet=True` for Bybit EU Testnet.
- Sign authenticated REST requests with HMAC or RSA. HTTP debug logs omit request headers, request parameters, and response payloads.
- Restore private subscriptions after successful authentication on reconnect. Ignore events from replaced connections and stop automatic reconnects after a manual close.
- Bound subscription waits and prevent concurrent subscriptions from overwriting callbacks. Report unacknowledged WebSocket trade requests as having an unknown outcome after disconnect, without resending them.

### Known Limitations

- EU Testnet returned `10024` for order placement and `110074` for operations on the closed `BTCPERP` contract. Those successful write paths remain unverified.
- The EU Testnet public linear WebSocket did not complete the HTTP upgrade during validation.
