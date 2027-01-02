import sys
import asyncio

async def client_connected(reader, writer):
    # Communicate with the client with
    # reader/writer streams.  For example:
    message = await reader.readline()
    print(message.decode())
    writer.write(message)
    await writer.drain()
    writer.close()
    await writer.wait_closed()

async def main(host, port):
    srv = await asyncio.start_server(
        client_connected, host, port)
    await srv.serve_forever()


sys.exit(asyncio.run(main(sys.argv[1], sys.argv[2])))