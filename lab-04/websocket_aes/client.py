import asyncio
import tornado.websocket

async def main():
    connection = await tornado.websocket.websocket_connect("ws://localhost:8889/websocket/")
    while True:
        message = input("Enter message ('exit' to quit): ")
        if message == "exit":
            break
        await connection.write_message(message)
        encrypted = await connection.read_message()
        if encrypted is None:
            print("Disconnected")
            break
        print("Encrypted message from server:", encrypted)
    connection.close()

if __name__ == "__main__":
    asyncio.run(main())
