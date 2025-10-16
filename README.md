# Human Hunter - A Turing Test-inspired Social Deduction Game

## Overview
This is a web-based game where one human player competes against four AI agents in a social deduction setting. The human tries to blend in while the AIs try to identify and vote out the human.

## Setup

### Prerequisites
- Python 3.8+
- Node.js 18+ (with npm). If you have an older version (like 10.x), you'll need to upgrade. On Ubuntu, the default apt version may be outdated. We recommend using Node Version Manager (nvm) to install Node.js 18:
  1. Install nvm:
     ```
     curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.7/install.sh | bash
     ```
     Then close and reopen your terminal, or run `source ~/.bashrc`.
  2. Install Node.js 18:
     ```
     nvm install 18
     nvm use 18
     ```
  3. Verify:
     ```
     node -v  # Should show v18.x.x
     npm -v
     ```
- An OpenAI API key for AI agents

### Backend Setup
1. Navigate to the backend directory:
   ```
   cd backend
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Set the OpenAI API key as an environment variable:
   ```
   export OPENAI_API_KEY='your-api-key-here'
   ```
4. Run the backend server:
   ```
   uvicorn main:app --reload
   ```

### Frontend Setup
1. Navigate to the frontend directory:
   ```
   cd frontend
   ```
2. Install dependencies:
   ```
   npm install
   ```
3. Run the frontend development server:
   ```
   npm run dev
   ```

### Playing the Game
- Open the frontend in your browser (usually at http://localhost:5173).
- The game will start automatically with you as the human player.
- Interact via the chat interface.

## Configuration
- In backend/ai.py, you can change the model name (default: 'gpt-4o-mini').
- Adjust game parameters like round times in backend/game.py if needed.
