import sys
import asyncio

server1 = ['server1', 9991]
server2 = ['server2', 9992]
server3 = ['server3', 9993]
BACKENDS = [server1, server2, server3]
servers_len = len(BACKENDS)
client_counter = 0

async def pipe(reader, writer, timeout=None):
    try:
        while(True):
            try:
                data = await asyncio.wait_for(reader.read(4096), timeout=timeout)
            except TimeoutError:
                print('timeout!')
                break
            else:
                if not data:
                    break
                writer.write(data)
                await writer.drain()
    finally:
        writer.close()
        await writer.wait_closed()


async def handle_client(client_reader, client_writer):
    global client_counter
    for _ in range(servers_len):
        try:
            backend_index = client_counter % servers_len
            client_counter = client_counter + 1

            server_reader, server_writer = await asyncio.open_connection(
                BACKENDS[backend_index][0], BACKENDS[backend_index][1])
            
        except OSError:
            print("Server on port " + str(BACKENDS[backend_index][1]) + " failed.")
        else:

            await asyncio.gather(
                    pipe(client_reader, server_writer), 
                    pipe(server_reader, client_writer, timeout=10))
                
            print("Server port: " + str(BACKENDS[backend_index][1]))
            break

    client_writer.close()
    await client_writer.wait_closed()
	
async def main(host, port):
    srv = await asyncio.start_server(
        handle_client, host, port)
    await srv.serve_forever()

   

sys.exit(asyncio.run(main('0.0.0.0', 8888)))

