from flask import Flask
from config import Config
from database import db

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

# Import models so SQLAlchemy knows about them
from models import Inventory

# Import routes
from routes.inventory import inventory_bp
from routes.external_api import external_api_bp

app.register_blueprint(inventory_bp)
app.register_blueprint(external_api_bp)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)