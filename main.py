import tkinter as tk
import multiprocessing
import time

def run_server():
    from server import ServerApp
    root = tk.Tk()
    app = ServerApp(root)
    root.mainloop()

def run_client():
    from client import ClientApp
    root = tk.Tk()
    app = ClientApp(root)
    root.mainloop()

if __name__ == "__main__":
    server_process = multiprocessing.Process(target=run_server)
    server_process.start()

    time.sleep(1) 
    client_process = multiprocessing.Process(target=run_client)
    client_process.start()

    server_process.join()
    client_process.join()