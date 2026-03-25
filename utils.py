import os
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from PIL import Image
import io

ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif', 'webp'}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_upload_file(file, upload_folder, subfolder='general'):
    """
    Save uploaded file with validation and generate thumbnail
    Returns: filename or None if invalid
    """
    if not file or file.filename == '':
        return None
    
    if not allowed_file(file.filename):
        return None
    
    # Create subfolder if it doesn't exist
    subfolder_path = os.path.join(upload_folder, subfolder)
    os.makedirs(subfolder_path, exist_ok=True)
    
    # Secure the filename
    filename = secure_filename(file.filename)
    filename = f"{int(__import__('time').time())}_{filename}"
    
    filepath = os.path.join(subfolder_path, filename)
    
    try:
        # Save original file
        file.save(filepath)
        
        # Create thumbnail (300x300)
        create_thumbnail(filepath, 300)
        
        return f"{subfolder}/{filename}"
    except Exception as e:
        print(f"Error saving file: {e}")
        return None

def create_thumbnail(filepath, size=300):
    """Create a thumbnail for the image"""
    try:
        img = Image.open(filepath)
        img.thumbnail((size, size), Image.Resampling.LANCZOS)
        
        # Save thumbnail
        thumb_path = filepath.rsplit('.', 1)[0] + '_thumb.jpg'
        img.save(thumb_path, 'JPEG', quality=85)
    except Exception as e:
        print(f"Error creating thumbnail: {e}")

def delete_upload_file(filepath, upload_folder):
    """Delete uploaded file and its thumbnail"""
    try:
        full_path = os.path.join(upload_folder, filepath)
        if os.path.exists(full_path):
            os.remove(full_path)
        
        # Delete thumbnail
        thumb_path = full_path.rsplit('.', 1)[0] + '_thumb.jpg'
        if os.path.exists(thumb_path):
            os.remove(thumb_path)
        
        return True
    except Exception as e:
        print(f"Error deleting file: {e}")
        return False

def hash_password(password):
    """Hash a password"""
    return generate_password_hash(password)

def verify_password(password, hash):
    """Verify a password against a hash"""
    return check_password_hash(hash, password)

