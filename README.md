# 📡 TCP-Based Centralized IoT Device Monitoring and Control System with Latency Analysis

---

## 📌 Project Overview

This project implements a **TCP (Transmission Control Protocol)-based client-server system** where a central server monitors and controls multiple IoT devices (clients). The system supports real-time communication, command execution, and latency (delay) analysis.

---

## 🎯 Objectives

* Design and implement a **multi-threaded TCP server** to handle multiple IoT clients simultaneously
* Develop client applications that send device status and execute commands
* Implement **latency analysis** using Round Trip Time (RTT)
* Ensure **basic security** using HMAC (Hash-based Message Authentication Code)

---

## ⚙️ Technologies Used

* **Python**
* **Socket Programming (TCP)**
* **JSON (JavaScript Object Notation)** – for data exchange
* **Multithreading** – to handle multiple clients
* **HMAC + SHA-256** – for message integrity

---

## 🔁 System Workflow

1. Client connects to server
2. Client sends device status
3. Server receives and processes status
4. Server sends command (e.g., PING)
5. Client executes command and returns response (PONG)
6. Server calculates latency (RTT)

---

## 🧠 Key Concepts

### 🔹 TCP (Transmission Control Protocol)

* Reliable communication
* Ensures no data loss
* Maintains connection

### 🔹 Socket

* Endpoint for communication between devices

### 🔹 JSON

* Structured format for sending data

### 🔹 Multithreading

* Allows multiple clients to connect simultaneously

### 🔹 Latency (RTT)

* Time taken for a message to go from server to client and back

---

## 🔐 Security (HMAC)

HMAC (Hash-based Message Authentication Code) is used to:

* Ensure **data integrity**
* Verify **message authenticity**

> Note: HMAC does not encrypt data; it only ensures the message is not modified.

---

## 📊 Sample Output

### Server:

```
[SERVER RUNNING] Waiting for clients...
[CONNECTED] ('127.0.0.1', 54321)
[STATUS] Device Active
[RESPONSE] {'result': 'PONG'}
[LATENCY] 0.0023 sec
```

### Client:

```
[COMMAND] {'command': 'PING'}
```

---

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### Step 2: Run Server

```
python server.py
```

### Step 3: Run Client (in a new terminal)

```
python client.py
```

### Step 4: (Optional)

Run multiple clients to simulate multiple devices:

```
python client.py
python client.py
```

---

## 📂 Project Structure

```
├── server.py      # Server code
├── client.py      # Client code
├── utils.py       # Helper functions (JSON + HMAC)
└── README.md      # Project documentation
```

---

## 🧪 Test Scenarios

* Client successfully connects to server
* Client sends device status
* Server sends command and receives response
* Latency is calculated and displayed
* Multiple clients handled simultaneously

---

## ⚠️ Limitations

* No encryption (only HMAC for integrity)
* Basic command system (PING/PONG)
* Console-based logging (no file/database storage)

---

## 🔮 Future Improvements

* Add **GUI dashboard**
* Implement **MQTT protocol**
* Add **SSL/TLS encryption**
* Store logs in database
* Deploy on **cloud platform**
* Use real IoT hardware (e.g., Raspberry Pi)

---

## 👥 Team Members

| Name            | SRN           |
| ---------       | ----------    |
| Meha Mahajan    | PES2UG24AM090 |
| Masti Choraria  | PES2UG24AM087 |
| Mayank Kedia    | PES2UG24AM088 |

---

## 🔗 GitHub Repository

👉 https://github.com/mayankkedia19/Remote-device-control-and-monitoring-system

---

## 📢 Conclusion

This project demonstrates a reliable TCP-based communication system capable of handling multiple IoT devices, executing commands, and performing latency analysis. It provides a strong foundation for real-world IoT monitoring and control systems.

---
