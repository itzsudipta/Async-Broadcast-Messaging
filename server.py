import asyncio
from websockets.asyncio.server import serve,broadcast

async def noop(websocket):
    await websocket.wait_closed()

async def broadcast_msg(server):
    #using for loop for broadcasting messages at regular intervals and limiting the cpu usage with sleep
    for i in range(5):
        message = "Hiiiiii !!  Rupaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
        broadcast(server.connections , message)
        await asyncio.sleep(2)

async def main():
    async with serve (noop,"localhost",8765) as server:
        print("The server is connected ")
        await broadcast_msg(server)

if __name__ == "__main__":
    asyncio.run(main())
