import asyncio, websockets
async def test():
    async with websockets.connect('ws://127.0.0.1:8000/ws/ews/1') as ws:
        print(await ws.recv())
        print('1')
        print(await ws.recv())
        print('2')
asyncio.run(test())
