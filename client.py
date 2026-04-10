import socket
import time
from utils import *

HOST = '127.0.0.1'
PORT = 10000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

while True:
    try:
        # Send status
        data = {"status": "Device Active"}
        msg = create_message(data)

        hmac_val = generate_hmac(msg)
        data["hmac"] = hmac_val

        final_msg = create_message(data)
        client.send(final_msg)

        # Receive command
        command_raw = client.recv(1024)
        if not command_raw:
            print("No data received from server")
            break

        try:
            command = parse_message(command_raw)
        except:
            print("Invalid JSON received:", command_raw)
            continue

        print("[COMMAND]", command)

        # Execute command
        if command["command"] == "PING":
            result = "PONG"
            response = {"result": result}
            client.send(create_message(response))

        time.sleep(1)

    except Exception as e:
        print("Error:", e)
        break

client.close()
