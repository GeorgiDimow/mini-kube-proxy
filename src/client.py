import sys
import asyncio

    

async def main(host, port):
    reader, writer = await asyncio.open_connection(
        host, port
    )

    writer.write('Hello world\n'.encode())
    await writer.drain()

    message = await reader.readline()
    print(message.decode())
    writer.close()
    await writer.wait_closed()

   

sys.exit(asyncio.run(main(sys.argv[1], int(sys.argv[2]))))