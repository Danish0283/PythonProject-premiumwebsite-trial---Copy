# -*- coding: utf-8 -*-
"""
CHIARO - Premium Restaurant Website
Main Application Entry Point
"""

import os
import sys
import io

# Set stdout to UTF-8 for Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from app import create_app, db
from app.models import MenuItem, GalleryImage, ContactMessage, TableBooking, AdminUser

# Create Flask app
app = create_app('development')

@app.shell_context_processor
def make_shell_context():
    """Context for Flask shell"""
    return {
        'db': db,
        'MenuItem': MenuItem,
        'GalleryImage': GalleryImage,
        'ContactMessage': ContactMessage,
        'TableBooking': TableBooking,
        'AdminUser': AdminUser
    }

@app.teardown_appcontext
def shutdown_session(exception=None):
    """Shutdown database session"""
    db.session.remove()

if __name__ == '__main__':
    print("""
    ========================================================
    
    CHIARO - Premium Pizzeria, Bistro & Coffee
    
    Starting Application...
    
    Website: http://localhost:5000
    Admin:   http://localhost:5000/admin/login
    
    Default Admin Credentials:
       Username: admin
       Password: Chiaro@2026
    
    ========================================================
    """)
    
    # Create database and tables
    with app.app_context():
        db.create_all()
        print("✓ Database initialized")
    
    # Run development server
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        use_reloader=True
    )
