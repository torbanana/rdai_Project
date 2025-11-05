## 🧠 Project Overview: A dockerised FastAPI serving of a model 

This project is a lightweight chatbot service that integrates a qwen3:1.7b model served by Ollama with a FastAPI backend, providing a simple API and minimal web UI to interact with the model.
- The FastAPI app acts as the backend API and web server.
- The Ollama container runs the qwen3:1.7b model and handles inference requests.
- A simple web interface allows chatting with the qwen3:1.7b model through the FastAPI backend.

## 📁 Project Structure
rdai_Project
│
├── Qwenchatbot/
│   ├── app.py              		# FastAPI app serving API endpoints and UI
│   ├── index.html          		# Minimal frontend UI for chatting with qwen3:1.7b
│   ├── Dockerfile          		# Dockerfile for FastAPI app container
│   └── requirements.txt    		# Python dependencies for FastAPI app
│
├── ollama/
│   ├── Dockerfile          		# Dockerfile for Ollama qwen3:1.7b container
│   ├── pull-Qwen.sh      		# Script to start Ollama server and pull qwen3:1.7b model
│
├── docker-compose.yml      		# Orchestrates FastAPI and Ollama containers
│
└── Iphigena_DockerImages.tar 	# Prebuilt Docker images archive

## 🚀 Quick Start
1. Build and start containers:
	Command: docker compose up --build
2. Open the chat UI
	Visit http://localhost:5005 in your browser.
3. Chat with Qwen by typing messages in the UI or via the /ask API.


## 💡 Closing Note
Built using FastAPI, Ollama & Docker, with valuable guidance and advice from ChatGPT.

## 👨‍💻 Author
Iphigena Peh

