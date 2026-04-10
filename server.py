import socket
import threading
import time
import json

HOST = '127.0.0.1'
PORT = 10000

def handle_client(conn, addr):
    print(f"[CONNECTED] {addr}")
    
    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break

            try:
                message = json.loads(data.decode())
            except:
                print("Invalid data received:", data)
                continue

            print(f"[STATUS] {message.get('status')}")

            # Send command
            command = {"command": "PING"}
            conn.send(json.dumps(command).encode())

            # Measure latency
            start_time = time.time()
            response = conn.recv(1024)
            end_time = time.time()

            if not response:
                break

            try:
                response_data = json.loads(response.decode())
            except:
                print("Invalid response:", response)
                continue

            latency = end_time - start_time

            print(f"[RESPONSE] {response_data}")
            print(f"[LATENCY] {latency:.4f} sec\n")

        except Exception as e:
            print("Error:", e)
            break

    conn.close()
    print(f"[DISCONNECTED] {addr}")

# Start server
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("[SERVER RUNNING] Waiting for clients...\n")

while True:
    conn, addr = server.accept()
    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()
    