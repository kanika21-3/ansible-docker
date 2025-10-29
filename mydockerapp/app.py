from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "🚀 Hello from Kanika’s Dockerized Flask App running via Ansible!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)

