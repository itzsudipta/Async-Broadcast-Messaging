#this is another client file to receive messages from the server to check  that broadcasting is working fine
import asyncio
from websockets.asyncio.client import connect

async def recv_msg():
    uri = "ws://localhost:8765"
    async with connect(uri) as websocket:
        async for message in websocket:
            print(f"Recieived from server :{message}")

if __name__ == "__main__":
        asyncio.run(recv_msg())