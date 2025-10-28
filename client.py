import asyncio
from websockets.asyncio.client import connect
#this function is used to receive messages from the server
async def recv_msg():
    uri = "ws://localhost:8765" 
    async with connect(uri) as websocket:
        #i use async for loop to continuously listen for messages from the server insted of websoceket.recv()
        async for message in websocket:
            print(f"Recieived from server :{message}")

if __name__ == "__main__":
        asyncio.run(recv_msg())