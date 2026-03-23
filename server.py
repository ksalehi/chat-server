import websockets
import asyncio

connected = {}

async def handler(websocket: websockets.ServerConnection):
    username = await websocket.recv()
    connected[websocket] = username
    try:
        async for message in websocket:
            print(f"Received: {message}")
            for other_websocket in connected:
                if websocket != other_websocket:
                    await other_websocket.send(f"{username}: {message}")
    finally:
        del connected[websocket]
        print(f"Client disconnected ({len(connected)} total)")


async def main():
    async with websockets.serve(handler, "localhost", 8765):
        await asyncio.Future()

asyncio.run(main())