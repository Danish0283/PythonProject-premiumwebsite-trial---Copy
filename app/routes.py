from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for, flash, current_app
from app import db
from app.models import MenuItem, GalleryImage, ContactMessage, TableBooking, MenuCategory
from app.forms import ContactForm, TableBookingForm
from functools import wraps

main_bp = Blueprint('main', __name__)

def get_menu_stats():
    """Get menu statistics"""
    return {
        'pizza_count': MenuItem.query.filter(MenuItem.category_rel.has(MenuCategory.name == 'Pizza')).count(),
        'coffee_count': MenuItem.query.filter(MenuItem.category_rel.has(MenuCategory.name == 'Coffee')).count(),
        'bistro_count': MenuItem.query.filter(MenuItem.category_rel.has(MenuCategory.name == 'Bistro')).count(),
    }

@main_bp.route('/')
def index():
    """Home page"""
    featured_items = MenuItem.query.filter_by(is_featured=True).limit(6).all()
    gallery_images = GalleryImage.query.limit(8).all()
    stats = get_menu_stats()
    
    return render_template('index.html', 
                         featured_items=featured_items, 
                         gallery_images=gallery_images,
                         stats=stats)

@main_bp.route('/menu')
def menu():
    """Menu page"""
    category_id = request.args.get('category_id', type=int)
    
    if category_id:
        items = MenuItem.query.filter_by(category_id=category_id).all()
    else:
        items = MenuItem.query.all()
    
    categories = MenuCategory.query.order_by(MenuCategory.display_order).all()
    stats = get_menu_stats()
    
    return render_template('menu.html', 
                         items=items, 
                         categories=categories,
                         current_category_id=category_id,
                         stats=stats)

@main_bp.route('/gallery')
def gallery():
    """Gallery page"""
    page = request.args.get('page', 1, type=int)
    images = GalleryImage.query.paginate(page=page, per_page=12)
    
    return render_template('gallery.html', images=images)

@main_bp.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@main_bp.route('/contact', methods=['GET', 'POST'])
def contact():
    """Contact page"""
    form = ContactForm()
    if form.validate_on_submit():
        message = ContactMessage(
            name=form.name.data,
            email=form.email.data,
            phone=form.phone.data,
            message=form.message.data
        )
        db.session.add(message)
        db.session.commit()
        flash('Thank you for your message! We will get back to you soon.', 'success')
        return redirect(url_for('main.contact'))
    
    return render_template('contact.html', form=form)

@main_bp.route('/book-table', methods=['GET', 'POST'])
def book_table():
    """Table booking page"""
    form = TableBookingForm()
    if form.validate_on_submit():
        booking = TableBooking(
            name=form.name.data,
            email=form.email.data,
            phone=form.phone.data,
            guests=form.guests.data,
            date=form.date.data,
            time=form.time.data,
            special_requests=form.special_requests.data
        )
        db.session.add(booking)
        db.session.commit()
        flash('Your table has been booked successfully! Check your email for confirmation.', 'success')
        return redirect(url_for('main.book_table'))
    
    return render_template('book_table.html', form=form)

@main_bp.route('/order')
def order():
    """Order page"""
    items = MenuItem.query.all()
    return render_template('order.html', items=items)

@main_bp.route('/api/search')
def api_search():
    """API endpoint for searching menu items"""
    query = request.args.get('q', '')
    
    if not query or len(query) < 2:
        return jsonify([])
    
    items = MenuItem.query.filter(
        (MenuItem.name.ilike(f'%{query}%')) |
        (MenuItem.description.ilike(f'%{query}%'))
    ).limit(10).all()
    
    results = [{
        'id': item.id,
        'name': item.name,
        'category': item.category,
        'price': item.price,
        'image': item.image or '/static/images/placeholder.jpg'
    } for item in items]
    
    return jsonify(results)

