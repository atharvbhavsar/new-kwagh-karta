import asyncio, websockets
async def test():
  async with websockets.connect('ws://localhost:8000/ws/ews/1') as ws:
    print(await ws.recv())
    print('Got first')
    print(await ws.recv())
    print('Got second')
    await asyncio.sleep(5)
asyncio.run(test())
