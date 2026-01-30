### 甚麼是 Fast Api
### ASGI 
Asynchronous Server Gateway Interface（非同步伺服器網關介面）。

### Uvicorn 
ASG 的 web Server

```mermaid
graph TD;
    A[Client Browser] -- 1. WebSocket handshake / HTTP Upgrade --> B[Uvicorn TCP Socket]
    B -- 2. 解析協議轉為 WebSocket --> C[ASGI Event]
    C -- 3. scope['type'] == 'websocket' --> D[FastAPI WebSocket Endpoint]
    D -- 4. 業務邏輯處理 --> E{數據傳輸}
    E -- await websocket.receive_text --> D
    D -- await websocket.send_text --> F[回傳給 Client]
```        

![alt text](./images/image.png)

    