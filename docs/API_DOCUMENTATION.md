# ZeTheta Social Trading Network Battle System — API Documentation
**Confidential — Property of ZeTheta Algorithms Private Limited**

---

## 1. Authentication Endpoints

### `POST /api/auth/login`
Authenticates a user and issues short-lived JWT access and rotating refresh tokens.
* **Request Body:**
  ```json
  {
    "username": "trader_alpha",
    "password": "secret_password"
  }
  ```
* **Response (200 OK):**
  ```json
  {
    "user": { "userId": "usr_abc123", "username": "trader_alpha", "role": "TRADER" },
    "accessToken": "eyJhbGciOi...",
    "refreshToken": "4a7c1e55-...",
    "expiresIn": 300
  }
  ```

---

## 2. Real-Time Trading & Order Matching

### `GET /api/trading/orderbook`
Retrieves top 10 bids and asks for market depth.
* **Query Params:** `symbol` (default: `NIFTY50`)
* **Response (200 OK):**
  ```json
  {
    "symbol": "NIFTY50",
    "bids": [{ "orderId": "ord_1", "userId": "u1", "price": 22035, "quantity": 3.4 }],
    "asks": [{ "orderId": "ord_2", "userId": "u2", "price": 22040, "quantity": 1.25 }]
  }
  ```

### `POST /api/trading/orders`
Submits a limit/market trade into the price-time matching engine.
* **Request Body:**
  ```json
  {
    "userId": "master_trader",
    "symbol": "NIFTY50",
    "side": "BUY",
    "quantity": 10,
    "price": 22040
  }
  ```
* **Response (200 OK):**
  ```json
  {
    "status": "SUCCESS",
    "order": { ... },
    "executions": [
      { "tradeId": "t_01", "price": 22040, "quantity": 10, "timestamp": 1700000000000 }
    ],
    "replicated": [
      { "followerId": "f_01", "trade": { "quantity": 5, "price": 22040.08 }, "slippage": 0.08 }
    ]
  }
  ```

---

## 3. Copy Trading Subscriptions

### `POST /api/copy/subscribe`
Follow and proportionally copy a master trader's portfolio actions.
* **Request Body:**
  ```json
  {
    "followerId": "follower_user",
    "masterId": "master_trader",
    "allocationPct": 0.35
  }
  ```

---

## 4. 1v1 Battle Arena & Tournaments

### `POST /api/battle/create`
Initialize a 1v1 head-to-head trading sprint room.
* **Request Body:**
  ```json
  {
    "roomId": "room_8491",
    "userId": "player_1",
    "username": "QuantAlpha",
    "rating": 1540
  }
  ```

### `POST /api/battle/join`
Join an open battle room and start the live countdown.
* **Request Body:**
  ```json
  {
    "roomId": "room_8491",
    "userId": "player_2",
    "username": "DeltaBeta",
    "rating": 1585
  }
  ```

---

## 5. WebSocket Event Channels (Port 4000)

| Event Name | Direction | Payload Description |
| :--- | :---: | :--- |
| `orderbook_update` | Server -> Client | Updated depth chart bids/asks arrays |
| `trade_executed` | Server -> Client | Fill execution notification |
| `copy_trade_executed` | Server -> Client | Broadcast of replicated follower fill & slippage |
| `battle_started` | Server -> Client | Match start sync with timer |
| `battle_resolved` | Server -> Client | Winner declaration & new ELO ratings |
