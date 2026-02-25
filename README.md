# TCP Multi-Client Chat Application

A real-time chat system built using **Python socket programming** that allows multiple clients to communicate through a centralized server over TCP.  
This project demonstrates networking fundamentals, concurrency handling, and reliable data transmission.

---

## Features
- Multi-client communication through a single server
- Reliable message delivery using TCP protocol
- Concurrent client handling using multithreading
- Broadcast messaging to all connected users
- Automatic client disconnection handling

---

## Concepts Demonstrated
- Client–Server Architecture
- TCP 3-Way Handshake
- Socket Programming
- Multithreading & Synchronization
- Concurrent connections handling
- Reliable packet transmission

---

## How It Works
1. The server starts and listens for incoming connections  
2. Clients connect using the server IP and port  
3. Each client is handled in a separate thread  
4. Messages from one client are broadcast to all others  
5. TCP guarantees ordered and reliable communication  

---

## Tech Stack
- Python
- Socket Library
- Threading Module

---

## Run Locally

### Start Server
python server.py
### Start Client (open multiple terminals)
python client.py

Enter server IP:
127.0.0.1

---

## Learning Outcome
This project demonstrates how real-time communication software works internally, including connection establishment, concurrency management, and reliable transmission — concepts commonly used in networking and telecom systems.

---

## Future Improvements
- Username support
- Private messaging
- GUI interface
- Encryption (secure communication)
