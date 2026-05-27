# main.py
from app import create_app
from config import DevelopmentConfig
from flask_login import LoginManager

app = create_app(config=DevelopmentConfig)


if __name__ == '__main__':
    app.run(debug=True)
