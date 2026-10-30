import socket
import tkinter as tk
from layout import ChatLayout

class ServerApp:
    def __init__(self, root, host='127.0.0.1', port=12345):
        self.root = root
        self.gui = ChatLayout(root, title="Server")

        self.gui.send_btn.config(command=self.send_message)
        self.gui.receive_btn.config(command=self.receive_message)

        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind((host, port))
        self.server_socket.listen(1)

        self.conn = None
        self.addr = None

        self.root.after(100, self.accept_connection)

    def accept_connection(self):
        """Non-blocking connection handler."""
        try:
            self.server_socket.settimeout(0.1)
            self.conn, self.addr = self.server_socket.accept()
            self.conn.setblocking(False)
        except socket.timeout:
            self.root.after(100, self.accept_connection)

    def send_message(self):
        if not self.conn:
            return

        msg = self.gui.get_input()
        if msg:
            formatted_msg = f"Server:{msg}"
            try:
                self.conn.sendall(formatted_msg.encode('utf-8'))
                self.gui.append_message(formatted_msg)
            except Exception as e:
                self.gui.append_message(f"Error: {e}")

    def receive_message(self):
        if not self.conn:
            return

        try:
            data = self.conn.recv(1024).decode('utf-8')
            if data:
                self.gui.append_message(data)
        except BlockingIOError:
            pass
        except Exception as e:
            self.gui.append_message(f"Error: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ServerApp(root)
    root.mainloop()