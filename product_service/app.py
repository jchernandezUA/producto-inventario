from flask import Flask
from blueprints.product_blueprint import product_bp
from blueprints.main_bluprint import main_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(main_bp, url_prefix='')
    app.register_blueprint(product_bp, url_prefix='/api')
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
