import sys
import asyncio

server1 = ['127.0.0.1', 9991]
server2 = ['127.0.0.1', 9992]
server3 = ['127.0.0.1', 9993]
servers = [server1, server2, server3]
servers_len = len(servers)
client_counter = 0

async def client_connected(client_reader, client_writer):
    global client_counter
    server = client_counter % servers_len
    client_counter = client_counter + 1

    server_reader, server_writer = await asyncio.open_connection(servers[server][0], servers[server][1])

    client_message = await client_reader.readline()
    print("Client message: " + client_message.decode())

    server_writer.write(client_message)
    await server_writer.drain()
    server_message = await server_reader.readline()
    client_writer.write(server_message)
    await client_writer.drain()
    print("Server message: " + server_message.decode())
    print("Server port: " + str(servers[server][1]))

    client_writer.close()
    await client_writer.wait_closed()
    server_writer.close()
    await server_writer.wait_closed()
        
	
async def main(host, port):
    srv = await asyncio.start_server(
        client_connected, host, port)
    await srv.serve_forever()

   

sys.exit(asyncio.run(main('127.0.0.1', 8888)))

