from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    """Home page route"""
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Flask App</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 50px auto;
                padding: 20px;
                background-color: #f5f5f5;
            }
            h1 {
                color: #333;
            }
            .container {
                background-color: white;
                padding: 30px;
                border-radius: 8px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Welcome to Flask!</h1>
            <p>This is a basic Flask application.</p>
            <p>Visit <a href="/api/hello">/api/hello</a> for a JSON response.</p>
        </div>
    </body>
    </html>
    '''

@app.route('/api/hello')
def hello():
    """API endpoint that returns JSON"""
    return jsonify({
        'message': 'Hello, World!',
        'status': 'success'
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
