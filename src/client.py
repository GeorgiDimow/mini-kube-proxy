import sys
import asyncio

    

async def main(host, port):
    reader, writer = await asyncio.open_connection(
        '127.0.0.1', 8888
    )

    writer.write('Hello world\n'.encode())

    message = await reader.readline()
    print(message.decode())

   

sys.exit(asyncio.run(main('127.0.0.1', 8888)))

