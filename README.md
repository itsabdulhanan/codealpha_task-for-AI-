# AI Chatbot with 3D Interface

## Overview
This project is an AI chatbot powered by Google's Gemini API with a 3D robot interface. The chatbot can answer questions, provide information, and interact with users through text or voice input.

## Features
- Interactive 3D robot visualization
- Text-based chat interface
- Voice input capability
- Powered by Google Gemini AI
- Responsive design for desktop and mobile

## Requirements
All required packages are listed in `requirements.txt`. Install them using:
```
pip install -r requirements.txt
```

## Running the Server
1. Make sure you have all dependencies installed
2. Run the server:
```
python server.py
```
3. The server will start and display access URLs:
   - Local access: http://127.0.0.1:5000
   - Network access: Your machine's IP address on port 5000

## Accessing the Chatbot
- **Local access**: Open http://127.0.0.1:5000 in your web browser
- **From other devices on the same network**: Use the network access URL displayed when starting the server

## Troubleshooting
- If the server doesn't start, check that all dependencies are installed
- If you can't connect from other devices, check your firewall settings
- Make sure the Gemini API key is valid

## License
This project is open source and available for personal and educational use.