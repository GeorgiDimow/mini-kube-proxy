import sys
import asyncio

    

async def main():
    reader, writer = await asyncio.open_connection(
        '127.0.0.1', 8888
    )

    writer.write('Hello world\n'.encode())
    await writer.drain()

    message = await reader.readline()
    print(message.decode())
    writer.close()
    await writer.wait_closed()

   

sys.exit(asyncio.run(main()))