from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html>
        <head>
            <title>Flask App</title>
        </head>
        <body>
            <h1>Welcome to My Flask App</h1>
            <p>This app is deployed by omj.</p>
            <img src="/img/dog2.jpg" width="300">
        </body>
    </html>
    '''

if __name__ == '__main__':
    app.run()
