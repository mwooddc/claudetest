# Basic Flask Application

A simple Flask web application with a home page and a JSON API endpoint.

## Features

- Home page with simple HTML interface
- JSON API endpoint at `/api/hello`
- Clean and minimal design

## Setup

1. Create a virtual environment:
```bash
python3 -m venv venv
```

2. Activate the virtual environment:
```bash
# On Linux/Mac
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

Start the Flask development server:
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Endpoints

- `GET /` - Home page with HTML interface
- `GET /api/hello` - Returns a JSON response with a greeting message

## Development

The application runs in debug mode by default, which enables:
- Auto-reloading on code changes
- Detailed error messages
- Interactive debugger
