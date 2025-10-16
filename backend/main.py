import asyncio
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from game import Game
from ai import AIHandler
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

game = Game()
connections = {}  # WebSocket connections, but since single player, maybe just one
ai_handler = AIHandler(game, connections)


@app.websocket("/ws/{player_id}")
async def websocket_endpoint(websocket: WebSocket, player_id: str):
    await websocket.accept()
    connections[player_id] = websocket
    try:
        await ai_handler.start_game(websocket)
        while True:
            data = await websocket.receive_json()
            await ai_handler.handle_message(data, websocket)
    except WebSocketDisconnect:
        del connections[player_id]
        # Handle disconnect if needed

# Additional routes if needed, e.g., start game
@app.get("/start")
async def start_game():
    game.reset()
    return {"message": "Game started"}
