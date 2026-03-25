# CHIARO - Premium Pizzeria, Bistro & Coffee Website

A modern, high-converting Flask-based restaurant website with premium UI/UX design and a complete admin panel for content management.

## 🎯 Features

### Frontend
- ✨ Premium, modern design with smooth animations
- 📱 Fully responsive mobile-first design
- 🍕 Dynamic menu system with filtering
- 📸 Beautiful gallery with modal viewer
- 📅 Table booking system
- 📧 Contact form with validation
- 🛒 Order placement integration
- 🌍 Location map embed
- ⭐ 4.8 rating showcase
- 🎨 Aesthetic, Pinterest-style design

### Admin Panel
- 🔐 Secure authentication system
- 📊 Beautiful dashboard with statistics
- 🍽️ Menu management (Add/Edit/Delete items)
- 🖼️ Gallery management (Upload/Delete images)
- 💬 Message inbox with viewer
- 📅 Booking management
- 📁 File upload with thumbnail generation

### Design System
- **Primary Color:** Deep Black (#0F0F0F)
- **Secondary Color:** Warm Beige (#F5E6D3)
- **Accent Color:** Olive Green (#6B705C)
- **Highlight Color:** Soft Gold (#D4AF37)
- **Typography:** Playfair Display (headings), Poppins (body)

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project directory**
   ```bash
   cd "D:\PythonProject premiumwebsite trial"
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

4. **Access the application**
   - Website: [http://localhost:5000](http://localhost:5000)
   - Admin Panel: [http://localhost:5000/admin/login](http://localhost:5000/admin/login)

### Default Admin Credentials
- **Username:** admin
- **Password:** Chiaro@2026

⚠️ **Important:** Change these credentials after first login in production!

## 📁 Project Structure

```
D:\PythonProject premiumwebsite trial/
│
├── main.py                          # Application entry point
├── config.py                        # Configuration settings
├── utils.py                         # Utility functions (file handling, security)
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
│
├── app/
│   ├── __init__.py                 # Flask app factory
│   ├── models.py                   # Database models
│   ├── forms.py                    # WTForms definitions
│   ├── routes.py                   # Frontend routes
│   ├── admin.py                    # Admin panel routes
│   │
│   ├── templates/
│   │   ├── base.html               # Base template (header, footer)
│   │   ├── index.html              # Home page
│   │   ├── menu.html               # Menu page
│   │   ├── gallery.html            # Gallery page
│   │   ├── about.html              # About page
│   │   ├── contact.html            # Contact page
│   │   ├── book_table.html         # Table booking page
│   │   ├── order.html              # Order page
│   │   │
│   │   └── admin/
│   │       ├── base.html           # Admin base template
│   │       ├── login.html          # Admin login page
│   │       ├── dashboard.html      # Admin dashboard
│   │       ├── menu_list.html      # Menu items list
│   │       ├── menu_form.html      # Menu item form
│   │       ├── gallery_list.html   # Gallery list
│   │       ├── gallery_form.html   # Gallery upload form
│   │       ├── messages.html       # Messages list
│   │       ├── view_message.html   # View single message
│   │       ├── bookings.html       # Bookings list
│   │       └── view_booking.html   # View single booking
│   │
│   └── static/
│       ├── css/
│       │   ├── style.css           # Main styles
│       │   └── admin.css           # Admin panel styles
│       ├── js/
│       │   └── main.js             # JavaScript functionality
│       ├── images/                 # Static images
│       └── uploads/                # User uploaded files
│           ├── menu/               # Menu item images
│           └── gallery/            # Gallery images
│
└── chiaro.db                        # SQLite database (auto-created)
```

## 🗄️ Database

### Models

#### MenuItem
- ID, Name, Category (Pizza/Coffee/Bistro)
- Description, Price
- Image, Featured flag
- Timestamps

#### GalleryImage
- ID, Title, Description
- Image, Type (Interior/Food/Ambiance)
- Timestamp

#### ContactMessage
- ID, Name, Email, Phone
- Message, Read flag
- Timestamp

#### TableBooking
- ID, Name, Email, Phone
- Guests, Date, Time
- Special requests
- Timestamp

#### AdminUser
- ID, Username, Password (hashed)
- Timestamp

## 🎨 Design Features

### Responsive Breakpoints
- Desktop: 1200px+
- Tablet: 768px - 1199px
- Mobile: Below 768px

### Animations
- Fade-in on scroll
- Smooth hover effects
- Slide transitions
- Floating elements

### Premium Elements
- Gradient backgrounds
- Soft shadows
- Rounded corners
- Smooth scroll behavior
- Icon integration (Font Awesome)

## 🔧 Configuration

Edit `config.py` to customize:
- Database URI
- Secret key (change for production)
- Upload folder settings
- Session configuration
- Admin credentials

## 📊 API Endpoints

### Public Routes
- `GET /` - Home page
- `GET /menu` - Menu page
- `GET /menu?category=Pizza` - Filter by category
- `GET /gallery` - Gallery
- `GET /about` - About page
- `GET /contact` - Contact form
- `POST /contact` - Submit contact message
- `GET /book-table` - Table booking page
- `POST /book-table` - Submit booking
- `GET /order` - Order page
- `GET /api/search?q=pizza` - Search menu items

### Admin Routes
- `GET /admin/login` - Admin login
- `POST /admin/login` - Submit login
- `GET /admin/logout` - Logout
- `GET /admin/dashboard` - Admin dashboard
- `GET /admin/menu` - Menu items list
- `GET /admin/menu/add` - Add item form
- `POST /admin/menu/add` - Submit item
- `GET /admin/menu/edit/<id>` - Edit item form
- `POST /admin/menu/edit/<id>` - Update item
- `POST /admin/menu/delete/<id>` - Delete item
- `GET /admin/gallery` - Gallery list
- `GET /admin/gallery/upload` - Upload form
- `POST /admin/gallery/upload` - Submit image
- `POST /admin/gallery/delete/<id>` - Delete image
- `GET /admin/messages` - Messages list
- `GET /admin/messages/<id>` - View message
- `POST /admin/messages/delete/<id>` - Delete message
- `GET /admin/bookings` - Bookings list
- `GET /admin/bookings/<id>` - View booking
- `POST /admin/bookings/delete/<id>` - Delete booking

## 🔐 Security Features

- Password hashing with Werkzeug
- Session management with secure cookies
- CSRF protection with Flask-WTF
- File upload validation
- SQL injection prevention (SQLAlchemy ORM)
- Secure form handling
- Admin authentication decorator

## 📦 Dependencies

- **Flask** (2.3.3) - Web framework
- **Flask-SQLAlchemy** (3.0.5) - ORM
- **Werkzeug** (2.3.7) - Security utilities
- **WTForms** (3.0.1) - Form handling
- **Pillow** (10.0.0) - Image processing
- **python-dotenv** (1.0.0) - Environment variables

## 🎯 Usage Guide

### Adding Menu Items
1. Login to admin panel: `/admin/login`
2. Go to Dashboard → Menu Items → Add Item
3. Fill in details: Name, Category, Description, Price
4. Upload image (optional)
5. Mark as featured if needed
6. Click Save

### Uploading Gallery Images
1. Login to admin panel
2. Go to Dashboard → Gallery → Upload Image
3. Choose image type: Interior, Food, or Ambiance
4. Upload image
5. Click Upload

### Viewing Messages
1. Login to admin panel
2. Go to Dashboard → Messages
3. Click View to read full message
4. Reply via email or delete

### Managing Bookings
1. Login to admin panel
2. Go to Dashboard → Bookings
3. View booking details
4. Contact customer or delete booking

## 🌐 Deployment

### For Production:

1. **Update config.py**
   ```python
   # Change to production
   app = create_app('production')
   
   # Set secure values
   SECRET_KEY = 'your-secure-random-key'
   ADMIN_PASSWORD = 'your-secure-password'
   ```

2. **Use WSGI server** (Gunicorn)
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 main:app
   ```

3. **Enable HTTPS** with SSL certificates

4. **Database** - Consider PostgreSQL instead of SQLite

5. **Cloud deployment** - Use Heroku, AWS, DigitalOcean, etc.

## 🐛 Troubleshooting

### Database errors
```bash
# Delete old database
rm chiaro.db

# Restart app - new database will be created
python main.py
```

### Import errors
```bash
# Ensure you're in correct directory
cd "D:\PythonProject premiumwebsite trial"

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Port already in use
```bash
# Change port in main.py
app.run(port=5001)
```

## 📝 Notes

- All images are stored in `app/static/uploads/`
- Database is SQLite (`chiaro.db`) - not suitable for high-traffic production
- Forms include both client-side and server-side validation
- Admin functions are protected with login decorator
- CSS uses CSS variables for easy theming

## 🎨 Customization

### Change Colors
Edit `app/static/css/style.css`:
```css
:root {
    --primary-dark: #0F0F0F;      /* Change here */
    --secondary-beige: #F5E6D3;
    --accent-green: #6B705C;
    --highlight-gold: #D4AF37;
}
```

### Add New Menu Categories
1. Edit `app/forms.py` - MenuItemForm choices
2. Edit `app/templates/menu.html` - Update categories list
3. Add category option in database

### Customize Admin Credentials
Edit `config.py`:
```python
ADMIN_USERNAME = 'your-username'
ADMIN_PASSWORD = 'your-password'
```

## 📱 Mobile Optimization

The website is fully optimized for mobile:
- Touch-friendly buttons and forms
- Fast loading times
- Responsive images
- Mobile-first CSS approach
- Optimized navigation

## ♿ Accessibility

- Semantic HTML
- ARIA labels where needed
- Keyboard navigation support
- Color contrast compliant
- Form labels associated with inputs

## 📄 License

This project is provided as-is for Chiaro restaurant.

## 📞 Support

For issues or questions, contact: hello@chiaro.in

---

**Made with ❤️ for Chiaro - Premium Pizzeria, Bistro & Coffee**

*Enjoy creating moments! ☕🍕*

