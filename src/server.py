import sys
import asyncio

async def client_connected(reader, writer):
    # Communicate with the client with
    # reader/writer streams.  For example:
    message = await reader.readline()
    print(message.decode())
    writer.write(message)
    await writer.drain()
    

async def main(host, port):
    srv = await asyncio.start_server(
        client_connected, host, port)
    await srv.serve_forever()

   

sys.exit(asyncio.run(main('127.0.0.1', 9999)))

