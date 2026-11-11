# BrightSteps Learning

A responsive React-based computer learning tool for students
who need a simple and accessible learning environment.

## Technologies

- React.js
- JavaScript
- HTML
- CSS
- React Router
- Lucide React
- Vite

## Features

1. Landing page
2. Student registration and login
3. Parent registration and login
4. Student dashboard
5. Parent dashboard
6. Alphabet learning
7. Number learning
8. Colour identification games
9. Object identification games
10. Student progress tracking
11. Adjustable font size
12. High contrast mode
13. Audio support
14. Simple navigation
15. Flask API integration structure

## Installation

Open the project folder in VS Code.

Install dependencies:

npm install

Start the development server:

npm run dev

Open the URL shown in the terminal.

Usually:

http://localhost:5173

## Flask integration

Copy `.env.example` to `.env`.

Set your backend URL:

VITE_API_BASE_URL=http://127.0.0.1:5000

Disable demo mode:

VITE_DEMO_MODE=false

Make sure your Flask backend provides the endpoints
used in `src/api.js`.