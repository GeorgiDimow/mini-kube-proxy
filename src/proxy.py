import sys
import asyncio

async def client_connected(client_reader, client_writer):
    # 2. connect to the real server on port 9000
	server_reader, server_writer = await asyncio.open_connection(
        '127.0.0.1', 9999
    )

    
    # 3-4. client -> server
	client_message = await client_reader.readline()
	print("Client message: " + client_message.decode())
    # 5-6. server -> client
	server_writer.write(client_message)
	server_message = await server_reader.readline()
	client_writer.write(server_message)
	print("Server message:" + server_message.decode)
    

    # 7. close both connections
	client_writer.drain()
	server_writer.drain()
    

async def main(host, port):
    srv = await asyncio.start_server(
        client_connected, host, port)
    await srv.serve_forever()

   

sys.exit(asyncio.run(main('127.0.0.1', 8888)))

