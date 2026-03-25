from flask import Blueprint, render_template, request, redirect, url_for, session, flash, current_app
from functools import wraps
from app import db
from app.models import MenuItem, GalleryImage, ContactMessage, TableBooking, AdminUser, MenuCategory
from app.forms import AdminLoginForm, MenuItemForm, GalleryUploadForm, MenuCategoryForm
from utils import save_upload_file, delete_upload_file, verify_password, hash_password
import os

admin_bp = Blueprint('admin', __name__)

def login_required(f):
    """Decorator to require admin login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session:
            flash('Please log in first.', 'warning')
            return redirect(url_for('admin.login'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Admin login"""
    if 'admin_id' in session:
        return redirect(url_for('admin.dashboard'))
    
    form = AdminLoginForm()
    if form.validate_on_submit():
        admin_user = AdminUser.query.filter_by(username=form.username.data).first()
        
        if admin_user and verify_password(form.password.data, admin_user.password_hash):
            session['admin_id'] = admin_user.id
            session['admin_username'] = admin_user.username
            session.permanent = True
            flash(f'Welcome back, {admin_user.username}!', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Invalid username or password.', 'danger')
    
    return render_template('admin/login.html', form=form)

@admin_bp.route('/logout')
def logout():
    """Admin logout"""
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('admin.login'))

@admin_bp.route('/dashboard')
@login_required
def dashboard():
    """Admin dashboard"""
    stats = {
        'total_menu_items': MenuItem.query.count(),
        'total_gallery_images': GalleryImage.query.count(),
        'total_messages': ContactMessage.query.count(),
        'unread_messages': ContactMessage.query.filter_by(read=False).count(),
        'total_bookings': TableBooking.query.count(),
        'recent_messages': ContactMessage.query.order_by(ContactMessage.created_at.desc()).limit(5).all(),
        'recent_bookings': TableBooking.query.order_by(TableBooking.created_at.desc()).limit(5).all(),
    }
    
    return render_template('admin/dashboard.html', stats=stats)

# Category Management Routes
@admin_bp.route('/categories')
@login_required
def categories_list():
    """List all menu categories"""
    categories = MenuCategory.query.order_by(MenuCategory.display_order).all()
    return render_template('admin/categories_list.html', categories=categories)

@admin_bp.route('/category/add', methods=['GET', 'POST'])
@login_required
def category_add():
    """Add new category"""
    form = MenuCategoryForm()
    if form.validate_on_submit():
        # Check if category already exists
        existing = MenuCategory.query.filter_by(name=form.name.data).first()
        if existing:
            flash('This category already exists!', 'danger')
            return redirect(url_for('admin.category_add'))
        
        category = MenuCategory(
            name=form.name.data,
            description=form.description.data,
            icon=form.icon.data,
            display_order=form.display_order.data
        )
        db.session.add(category)
        db.session.commit()
        flash(f'Category "{category.name}" added successfully!', 'success')
        return redirect(url_for('admin.categories_list'))
    
    return render_template('admin/category_form.html', form=form, title='Add Category')

@admin_bp.route('/category/edit/<int:category_id>', methods=['GET', 'POST'])
@login_required
def category_edit(category_id):
    """Edit category"""
    category = MenuCategory.query.get_or_404(category_id)
    form = MenuCategoryForm()
    
    if form.validate_on_submit():
        # Check if name is being changed and new name already exists
        if form.name.data != category.name:
            existing = MenuCategory.query.filter_by(name=form.name.data).first()
            if existing:
                flash('This category name already exists!', 'danger')
                return render_template('admin/category_form.html', form=form, title=f'Edit {category.name}')
        
        category.name = form.name.data
        category.description = form.description.data
        category.icon = form.icon.data
        category.display_order = form.display_order.data
        db.session.commit()
        flash(f'Category "{category.name}" updated successfully!', 'success')
        return redirect(url_for('admin.categories_list'))
    elif request.method == 'GET':
        form.name.data = category.name
        form.description.data = category.description
        form.icon.data = category.icon
        form.display_order.data = category.display_order
    
    return render_template('admin/category_form.html', form=form, title=f'Edit {category.name}')

@admin_bp.route('/category/delete/<int:category_id>', methods=['POST'])
@login_required
def category_delete(category_id):
    """Delete category"""
    category = MenuCategory.query.get_or_404(category_id)
    
    # Check if category has items
    if category.items:
        flash(f'Cannot delete category "{category.name}" - it has {len(category.items)} items. Delete items first.', 'danger')
        return redirect(url_for('admin.categories_list'))
    
    name = category.name
    db.session.delete(category)
    db.session.commit()
    flash(f'Category "{name}" deleted successfully!', 'success')
    return redirect(url_for('admin.categories_list'))

# Menu Management Routes
@admin_bp.route('/menu')
@login_required
def menu_list():
    """List all menu items"""
    page = request.args.get('page', 1, type=int)
    category_id = request.args.get('category_id', type=int)
    
    query = MenuItem.query
    if category_id:
        query = query.filter_by(category_id=category_id)
    
    items = query.paginate(page=page, per_page=10)
    categories = MenuCategory.query.order_by(MenuCategory.display_order).all()
    
    return render_template('admin/menu_list.html', 
                         items=items, 
                         categories=categories,
                         category_id=category_id)

@admin_bp.route('/menu/add', methods=['GET', 'POST'])
@login_required
def menu_add():
    """Add new menu item"""
    form = MenuItemForm()
    form.category_id.choices = [(cat.id, cat.name) for cat in MenuCategory.query.order_by(MenuCategory.display_order).all()]
    
    if form.validate_on_submit():
        image_filename = None
        if form.image.data:
            image_filename = save_upload_file(form.image.data, current_app.config['UPLOAD_FOLDER'], 'menu')
        
        try:
            price = float(form.price.data)
        except ValueError:
            flash('Invalid price format.', 'danger')
            return redirect(url_for('admin.menu_add'))
        
        item = MenuItem(
            name=form.name.data,
            category_id=form.category_id.data,
            description=form.description.data,
            price=price,
            image=image_filename,
            is_featured=form.is_featured.data
        )
        db.session.add(item)
        db.session.commit()
        flash(f'Menu item "{item.name}" added successfully!', 'success')
        return redirect(url_for('admin.menu_list'))
    
    return render_template('admin/menu_form.html', form=form, title='Add Menu Item')

@admin_bp.route('/menu/edit/<int:item_id>', methods=['GET', 'POST'])
@login_required
def menu_edit(item_id):
    """Edit menu item"""
    item = MenuItem.query.get_or_404(item_id)
    form = MenuItemForm()
    form.category_id.choices = [(cat.id, cat.name) for cat in MenuCategory.query.order_by(MenuCategory.display_order).all()]
    
    if form.validate_on_submit():
        # Handle image upload
        if form.image.data:
            if item.image:
                delete_upload_file(item.image, current_app.config['UPLOAD_FOLDER'])
            image_filename = save_upload_file(form.image.data, current_app.config['UPLOAD_FOLDER'], 'menu')
            item.image = image_filename
        
        item.name = form.name.data
        item.category_id = form.category_id.data
        item.description = form.description.data
        item.is_featured = form.is_featured.data
        
        try:
            item.price = float(form.price.data)
        except ValueError:
            flash('Invalid price format.', 'danger')
            return render_template('admin/menu_form.html', form=form, title=f'Edit {item.name}')
        
        db.session.commit()
        flash(f'Menu item "{item.name}" updated successfully!', 'success')
        return redirect(url_for('admin.menu_list'))
    elif request.method == 'GET':
        form.name.data = item.name
        form.category_id.data = item.category_id
        form.description.data = item.description
        form.price.data = str(item.price)
        form.is_featured.data = item.is_featured
    
    return render_template('admin/menu_form.html', form=form, title=f'Edit {item.name}')

@admin_bp.route('/menu/delete/<int:item_id>', methods=['POST'])
@login_required
def menu_delete(item_id):
    """Delete menu item"""
    item = MenuItem.query.get_or_404(item_id)
    
    if item.image:
        delete_upload_file(item.image, current_app.config['UPLOAD_FOLDER'])
    
    item_name = item.name
    db.session.delete(item)
    db.session.commit()
    flash(f'Menu item "{item_name}" deleted successfully!', 'success')
    return redirect(url_for('admin.menu_list'))

# Gallery Management Routes
@admin_bp.route('/gallery')
@login_required
def gallery_list():
    """List all gallery images"""
    page = request.args.get('page', 1, type=int)
    images = GalleryImage.query.paginate(page=page, per_page=12)
    
    return render_template('admin/gallery_list.html', images=images)

@admin_bp.route('/gallery/upload', methods=['GET', 'POST'])
@login_required
def gallery_upload():
    """Upload gallery image"""
    form = GalleryUploadForm()
    if form.validate_on_submit():
        image_filename = save_upload_file(form.image.data, current_app.config['UPLOAD_FOLDER'], 'gallery')
        
        if image_filename:
            image = GalleryImage(
                title=form.title.data,
                description=form.description.data,
                image_type=form.image_type.data,
                image=image_filename
            )
            db.session.add(image)
            db.session.commit()
            flash('Image uploaded successfully!', 'success')
            return redirect(url_for('admin.gallery_list'))
        else:
            flash('Error uploading image.', 'danger')
    
    return render_template('admin/gallery_form.html', form=form)

@admin_bp.route('/gallery/delete/<int:image_id>', methods=['POST'])
@login_required
def gallery_delete(image_id):
    """Delete gallery image"""
    image = GalleryImage.query.get_or_404(image_id)
    
    if image.image:
        delete_upload_file(image.image, current_app.config['UPLOAD_FOLDER'])
    
    db.session.delete(image)
    db.session.commit()
    flash('Image deleted successfully!', 'success')
    return redirect(url_for('admin.gallery_list'))

# Messages Management Routes
@admin_bp.route('/messages')
@login_required
def messages():
    """View contact messages"""
    page = request.args.get('page', 1, type=int)
    messages = ContactMessage.query.order_by(ContactMessage.created_at.desc()).paginate(page=page, per_page=10)
    
    return render_template('admin/messages.html', messages=messages)

@admin_bp.route('/messages/<int:message_id>')
@login_required
def view_message(message_id):
    """View single message"""
    message = ContactMessage.query.get_or_404(message_id)
    message.read = True
    db.session.commit()
    
    return render_template('admin/view_message.html', message=message)

@admin_bp.route('/messages/delete/<int:message_id>', methods=['POST'])
@login_required
def delete_message(message_id):
    """Delete message"""
    message = ContactMessage.query.get_or_404(message_id)
    db.session.delete(message)
    db.session.commit()
    flash('Message deleted successfully!', 'success')
    return redirect(url_for('admin.messages'))

# Bookings Management Routes
@admin_bp.route('/bookings')
@login_required
def bookings():
    """View table bookings"""
    page = request.args.get('page', 1, type=int)
    bookings = TableBooking.query.order_by(TableBooking.created_at.desc()).paginate(page=page, per_page=10)
    
    return render_template('admin/bookings.html', bookings=bookings)

@admin_bp.route('/bookings/<int:booking_id>')
@login_required
def view_booking(booking_id):
    """View single booking"""
    booking = TableBooking.query.get_or_404(booking_id)
    
    return render_template('admin/view_booking.html', booking=booking)

@admin_bp.route('/bookings/delete/<int:booking_id>', methods=['POST'])
@login_required
def delete_booking(booking_id):
    """Delete booking"""
    booking = TableBooking.query.get_or_404(booking_id)
    db.session.delete(booking)
    db.session.commit()
    flash('Booking deleted successfully!', 'success')
    return redirect(url_for('admin.bookings'))

