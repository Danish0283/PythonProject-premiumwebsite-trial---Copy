from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()

def create_app(config_name='development'):
    """Application factory"""
    app = Flask(__name__)
    
    # Load configuration
    if config_name == 'production':
        from config import ProductionConfig
        app.config.from_object(ProductionConfig)
    elif config_name == 'testing':
        from config import TestingConfig
        app.config.from_object(TestingConfig)
    else:
        from config import DevelopmentConfig
        app.config.from_object(DevelopmentConfig)
    
    # Initialize database
    db.init_app(app)
    
    # Create upload folder
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Register blueprints
    from app.routes import main_bp
    from app.admin import admin_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')
    
    # Create database tables
    with app.app_context():
        db.create_all()
        # Initialize default categories if not exists
        from app.models import AdminUser, MenuCategory
        from utils import hash_password
        
        # Create default categories
        default_categories = [
            {'name': 'Pizza', 'icon': 'fas fa-pizza-slice'},
            {'name': 'Coffee', 'icon': 'fas fa-coffee'},
            {'name': 'Bistro', 'icon': 'fas fa-utensils'}
        ]
        for idx, cat_data in enumerate(default_categories):
            if MenuCategory.query.filter_by(name=cat_data['name']).first() is None:
                cat = MenuCategory(
                    name=cat_data['name'],
                    icon=cat_data['icon'],
                    display_order=idx
                )
                db.session.add(cat)
        
        # Initialize admin user if not exists
        if AdminUser.query.filter_by(username=app.config['ADMIN_USERNAME']).first() is None:
            admin_user = AdminUser(
                username=app.config['ADMIN_USERNAME'],
                password_hash=hash_password(app.config['ADMIN_PASSWORD'])
            )
            db.session.add(admin_user)
        
        db.session.commit()
        print(f"✓ Database initialized")
    
    return app

