import socket
import tkinter as tk
from layout import ChatLayout

class ClientApp:
    def __init__(self, root, host='127.0.0.1', port=12345):
        self.root = root
        self.gui = ChatLayout(root, title="Client")

        self.gui.send_btn.config(command=self.send_message)
        self.gui.receive_btn.config(command=self.receive_message)

        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.connect_to_server(host, port)

    def connect_to_server(self, host, port):
        try:
            self.client_socket.connect((host, port))
            self.client_socket.setblocking(False)
        except Exception as e:
            self.gui.append_message(f"Connection error: {e}")

    def send_message(self):
        msg = self.gui.get_input()
        if msg:
            formatted_msg = f"Client:{msg}"
            try:
                self.client_socket.sendall(formatted_msg.encode('utf-8'))
                self.gui.append_message(formatted_msg)
            except Exception as e:
                self.gui.append_message(f"Error: {e}")

    def receive_message(self):
        try:
            data = self.client_socket.recv(1024).decode('utf-8')
            if data:
                self.gui.append_message(data)
        except BlockingIOError:
            pass
        except Exception as e:
            self.gui.append_message(f"Error: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ClientApp(root)
    root.mainloop()