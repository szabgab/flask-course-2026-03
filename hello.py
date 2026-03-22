from flask import Flask

#print(__name__)
app = Flask(__name__)

@app.route("/")
def main():
    return "Hello World! Again"

# https://python.code-maven.com/
# https://python.code-maven.com/python-flask/python-flask-installation
