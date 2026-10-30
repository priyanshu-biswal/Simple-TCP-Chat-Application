# Simple TCP Chat Application

This project is a lightweight client-server chat application built with Python and Tkinter. It allows a server and a client to exchange messages over a local TCP connection using separate GUI windows.

## Features

- Simple server-client architecture
- Real-time message sending and receiving over TCP
- Tkinter-based graphical interface
- Local communication on `127.0.0.1` using port `12345`
- Easy to run and modify for learning or basic networking demos

## Project Structure

- `main.py` - Starts both server and client processes
- `server.py` - Server-side chat application
- `client.py` - Client-side chat application
- `layout.py` - Shared Tkinter chat window layout

## How It Works

The app creates a TCP socket connection between the server and the client.

- The server listens for incoming connections
- The client connects to the server
- Both ends use a shared `ChatLayout` interface to display messages
- Messages are sent with a prefix such as `Server:` or `Client:`
- A manual "Receive" button checks for incoming data on the socket

## Requirements

- Python 3.x
- Tkinter (included with most standard Python installations)

## Running the Application

From the project directory, run:

```bash
python main.py
```

This will launch the server and client windows automatically.

## Notes

- The application is designed for local network communication on the same machine.
- It is a basic example and can be extended to support:
  - multiple clients
  - message timestamps
  - chat history persistence
  - encrypted communication
  - better error handling and reconnect logic

## Example Usage

1. Run `python main.py`
2. The server window opens and waits for the client connection
3. The client connects automatically
4. Type a message in either window and click `Send`
5. Click `Recieve` to fetch incoming messages from the socket

## License

This project is provided as a simple educational example and is free to use and modify.
