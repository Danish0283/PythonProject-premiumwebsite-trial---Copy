# Chiaro - Premium Restaurant Website & Admin Panel

A modern, full-featured restaurant website with an integrated admin panel for content management. Built with Flask backend and responsive HTML/CSS/JS frontend.

## ✨ Features

### 📱 Public Website
- **Responsive Design**: Mobile-first design that works on all devices
- **Menu Management**: Dynamic menu system with category filtering
- **Gallery**: Beautiful image gallery with smooth animations
- **Booking System**: Table reservation with email notifications
- **Contact Form**: Customer inquiries with admin notifications
- **Order System**: Online ordering interface
- **Smooth Animations**: CSS3 animations and transitions for modern UX

### 🔧 Admin Panel
- **Dashboard**: Overview of business metrics
- **Menu Management**: Add, edit, delete menu items with categories
- **Category Management**: Create and organize menu categories dynamically
- **Gallery Management**: Upload and manage gallery images
- **Booking Management**: View and manage table reservations
- **Message Management**: Read and respond to customer inquiries
- **User Authentication**: Secure admin login

### 📊 Database Features
- SQLite database with 6 models
- Relational category system for flexible menu organization
- File upload support for images
- Automatic data validation

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip package manager
- Git

### Step 1: Clone Repository
```bash
git clone https://github.com/yourusername/chiaro-restaurant.git
cd chiaro-restaurant
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python main.py
```

The application will start on `http://localhost:5000`

### Step 5: Access Admin Panel
- Navigate to `http://localhost:5000/admin/login`
- Default credentials:
  - Username: `admin`
  - Password: `Chiaro@2026`

## 📂 Project Structure

```
chiaro-restaurant/
├── app/
│   ├── __init__.py           # Flask app factory
│   ├── models.py             # Database models
│   ├── forms.py              # WTForms form definitions
│   ├── routes.py             # Public website routes
│   ├── admin.py              # Admin panel routes
│   ├── static/
│   │   ├── css/
│   │   │   ├── style.css     # Main stylesheet with animations
│   │   │   └── admin.css     # Admin panel styles
│   │   ├── js/
│   │   │   └── main.js       # JavaScript functionality
│   │   └── uploads/
│   │       └── menu/         # Menu item images
│   └── templates/
│       ├── base.html         # Base template
│       ├── index.html        # Home page
│       ├── menu.html         # Menu page
│       ├── gallery.html      # Gallery page
│       ├── about.html        # About page
│       ├── contact.html      # Contact form
│       ├── book_table.html   # Table booking
│       ├── order.html        # Order page
│       └── admin/
│           ├── base.html     # Admin base template
│           ├── dashboard.html
│           ├── login.html
│           ├── menu_list.html
│           ├── menu_form.html
│           ├── categories_list.html
│           ├── category_form.html
│           ├── gallery_list.html
│           ├── gallery_form.html
│           ├── messages.html
│           └── bookings.html
├── static_site/              # Static HTML for GitHub Pages
├── main.py                   # Application entry point
├── config.py                 # Configuration settings
├── utils.py                  # Utility functions
├── requirements.txt          # Python dependencies
└── migrate_categories.py     # Database migration script
```

## 📝 Database Models

### MenuCategory
Manages menu categories with display order and icons
- `id`: Primary key
- `name`: Category name
- `description`: Category description
- `icon`: Font Awesome icon class
- `display_order`: Display order
- `items`: Relationship to MenuItem

### MenuItem
Represents individual menu items
- `id`: Primary key
- `name`: Item name
- `category_id`: Foreign key to MenuCategory
- `description`: Item description
- `price`: Item price
- `image`: Image filename
- `is_featured`: Featured status

### GalleryImage
Gallery images
- `id`: Primary key
- `filename`: Image filename
- `caption`: Image caption
- `created_at`: Upload timestamp

### ContactMessage
Customer inquiries
- `id`: Primary key
- `name`: Sender name
- `email`: Sender email
- `message`: Message content
- `read`: Read status
- `created_at`: Submission timestamp

### TableBooking
Table reservations
- `id`: Primary key
- `name`: Guest name
- `email`: Guest email
- `phone`: Guest phone
- `date`: Reservation date
- `time`: Reservation time
- `guests`: Number of guests
- `status`: Booking status

### AdminUser
Admin credentials
- `id`: Primary key
- `username`: Admin username
- `password_hash`: Hashed password

## 🗄️ Database Migrations

### For Existing Installations (Upgrading from String Categories)

If upgrading from a previous version that had categories as strings:

```bash
python migrate_categories.py
```

This script will:
1. Create MenuCategory records for existing categories (Pizza, Coffee, Bistro)
2. Migrate existing MenuItem records to use category_id
3. Display migration summary

## 🌐 GitHub Pages Deployment

The `static_site/` folder contains a static version for GitHub Pages hosting.

### Steps to Deploy:

1. **Copy static files to GitHub Pages branch:**
   ```bash
   git add static_site/
   git commit -m "Update static site for GitHub Pages"
   git push origin main
   ```

2. **In GitHub repository settings:**
   - Go to Settings → Pages
   - Select `main` branch, `/static_site` folder as source
   - Click Save

3. **Your site will be published at:**
   ```
   https://yourusername.github.io/chiaro-restaurant/
   ```

## 🎨 Customization

### Update Restaurant Information

Edit `config.py`:
```python
RESTAURANT_NAME = "Chiaro"
RESTAURANT_EMAIL = "contact@chiaro.com"
RESTAURANT_PHONE = "+91-XXXXX-XXXXX"
RESTAURANT_ADDRESS = "Your address here"
```

### Update Branding

Edit `app/static/css/style.css`:
- Primary Color: `#D4AF37` (Gold)
- Secondary Color: `#6B705C` (Olive)
- Background: `#0F0F0F` (Dark)
- Text: `#F5E6D3` (Cream)

### Add New Menu Categories

Via admin panel:
1. Login to admin
2. Navigate to Categories
3. Click "Add Category"
4. Fill in name, description, icon (Font Awesome class), and display order
5. Save

## 🔐 Security Notes

- Change default admin password immediately
- Use environment variables for sensitive data
- Enable HTTPS in production
- Set `DEBUG = False` in production
- Use strong database passwords

## 📧 Email Configuration

For production email notifications, update `config.py`:
```python
MAIL_SERVER = 'smtp.gmail.com'
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_USERNAME = 'your-email@gmail.com'
MAIL_PASSWORD = 'your-app-password'
```

## 🐛 Troubleshooting

### Admin credentials not working
- Reset by running: `python` → `from app import create_app, db` → `app = create_app()` → `with app.app_context(): from app.models import AdminUser; AdminUser.query.delete(); db.session.commit()`
- Restart application to recreate default admin

### Database issues
- Delete `instance/` folder to reset database
- Run `migrate_categories.py` if upgrading from older version

### Images not showing
- Ensure images are in `app/uploads/` folder
- Check file permissions
- Use supported formats: jpg, png, gif

## 📱 Mobile Optimization

The site includes:
- Responsive grid layouts
- Touch-friendly buttons (min 44x44px)
- Mobile-optimized forms
- Smooth scrolling
- Fast animations

## 🎯 Performance Tips

1. Optimize images before uploading
2. Enable browser caching
3. Minimize CSS/JS in production
4. Use CDN for static assets
5. Monitor database query performance

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🤝 Support

For issues or feature requests, please open an issue on GitHub.

## 🎉 Credits

Built with:
- Flask 2.3.3
- SQLAlchemy 2.0
- Bootstrap Icons (Font Awesome 6.4.0)
- Google Fonts (Playfair Display & Poppins)

---

**Last Updated**: 2024
**Version**: 1.0.0
