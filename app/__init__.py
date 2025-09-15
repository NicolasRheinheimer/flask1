from flask import Flask
from .routes import main_bp
from .models import db

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hello.db'
    db.init_app(app)

    with app.app_context():
        db.create_all()
    
    app.register_blueprint(main_bp)

    return app