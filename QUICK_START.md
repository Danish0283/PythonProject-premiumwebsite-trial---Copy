# Chiaro Restaurant - Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### Step 1: Start the App
```bash
cd "d:\PythonProject premiumwebsite trial - Copy"
python main.py
```

### Step 2: Access the Website
- **Website**: http://localhost:5000
- **Admin Panel**: http://localhost:5000/admin/login

### Step 3: Login to Admin
- **Username**: admin
- **Password**: Chiaro@2026

### Step 4: Manage Categories
1. Click "Categories" in sidebar
2. Click "Add Category" button
3. Fill in:
   - Name (e.g., "Desserts")
   - Description (optional)
   - Icon (Font Awesome class, e.g., "fas fa-cake-slice")
   - Display Order (numeric)
4. Click Save

### Step 5: Add Menu Items
1. Click "Menu Items" in sidebar
2. Click "Add Item" button
3. Select category from dropdown
4. Fill in item details
5. Upload image (optional)
6. Click Save

## 📋 Common Tasks

### How to Add a New Restaurant Section?
1. Go to Admin → Categories
2. Click "Add Category"
3. Enter details (name, icon, order)
4. Items in that category appear automatically on website

### How to Upload Gallery Images?
1. Go to Admin → Gallery
2. Click "Upload Image"
3. Select image file
4. Add caption (optional)
5. Click Upload

### How to View Messages/Bookings?
1. Go to Admin → Messages (for contact form submissions)
2. Go to Admin → Bookings (for table reservations)
3. Click on item to view details

### How to Deploy to GitHub?
1. Copy all files from `/static_site/` folder
2. Push to GitHub repository
3. Enable Pages in Settings → Pages
4. Select `/static_site` as source
5. Your site will be at: `https://yourusername.github.io/chiaro`

## 🎨 Customize Your Restaurant

### Change Restaurant Name
Edit `config.py`:
```python
RESTAURANT_NAME = "Your Restaurant Name"
RESTAURANT_EMAIL = "your@email.com"
RESTAURANT_PHONE = "+91-XXXXX-XXXXX"
```

### Change Colors
Edit `app/static/css/style.css`:
```css
:root {
    --primary-color: #D4AF37;      /* Gold - change this */
    --secondary-color: #6B705C;    /* Olive - change this */
    --bg-dark: #0F0F0F;            /* Dark background */
    --text-light: #F5E6D3;         /* Light text */
}
```

### Change Logo Text
Edit all HTML files and replace "Chiaro" with your name

### Add Your Images
1. Replace placeholder images in static files
2. Upload real menu/gallery images through admin panel

## 🔒 Security Tips

1. **Change Admin Password**
   - Login → Settings → Change Password

2. **Use Strong Database**
   - For production, use PostgreSQL instead of SQLite

3. **Enable HTTPS**
   - Use SSL certificates in production

4. **Hide Debug Mode**
   - Set `DEBUG = False` in config.py for production

5. **Backup Database**
   - Regularly backup your SQLite database file

## 📱 Device Testing

### Test on Mobile
1. Get your IP: Open terminal → `ipconfig` → Find "IPv4 Address"
2. Open browser on phone: `http://<YOUR_IP>:5000`
3. Test all pages and forms

### Test on Desktop
- Open http://localhost:5000 in Chrome/Firefox/Safari

### Check Responsive Design
- Open DevTools (F12)
- Click device toggle (Ctrl+Shift+M)
- Try different screen sizes

## 🐛 Troubleshooting

### "Address already in use" Error
Port 5000 is already running. Either:
- Stop the other process
- Change port in `main.py`: `app.run(port=5001)`

### "Database error" When Accessing Admin
- Delete `instance/` folder
- Restart app (it will recreate the database)

### Images Not Showing
- Check files are in `app/uploads/menu/` folder
- Verify file extensions are .jpg, .png, .gif
- Check file permissions

### Admin Login Not Working
- Default credentials: admin / Chiaro@2026
- If changed, you need to reset (see database troubleshooting above)

### Category Filter Not Working
- Refresh page (Ctrl+F5)
- Make sure categories have menu items
- Check category_id values in database

## 📧 Enable Email Notifications

To send real emails for bookings and messages:

1. Edit `config.py`:
```python
MAIL_SERVER = 'smtp.gmail.com'
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_USERNAME = 'your-email@gmail.com'
MAIL_PASSWORD = 'your-app-password'  # Get from Gmail settings
```

2. Uncomment email sending in forms

## 🌐 Production Deployment

### Using Heroku (Free Tier)
1. Install Heroku CLI
2. Create `Procfile`: `web: gunicorn main:app`
3. Install dependencies: `pip install gunicorn`
4. Deploy: `heroku create` then `git push heroku main`

### Using AWS/DigitalOcean
1. Set up Ubuntu server
2. Install Python, PostgreSQL
3. Deploy using Git
4. Use Nginx + Gunicorn

### Using PythonAnywhere
1. Upload files to PythonAnywhere
2. Set up web app in dashboard
3. Configure WSGI file
4. Enable HTTPS

## 📞 Getting Help

Check these files for more info:
- `DEPLOYMENT_GUIDE.md` - Full installation & deployment
- `IMPLEMENTATION_COMPLETE.md` - Complete feature list
- `README.md` - Project overview
- Comments in code files

## 🎯 Performance Tips

1. **Optimize Images**
   - Use TinyPNG.com to compress images
   - Use WebP format for faster loading

2. **Enable Caching**
   - Browser caching headers in production
   - Set Cache-Control in web server

3. **Database Optimization**
   - Add indexes for frequently queried columns
   - Archive old messages/bookings

4. **CDN Usage**
   - Serve static assets from CDN
   - Use CloudFlare for free CDN

## 📊 Default Categories

When you first run the app, these categories are created:
- **Pizza** 🍕 (fas fa-pizza-slice)
- **Coffee** ☕ (fas fa-mug-hot)
- **Bistro** 🍽️ (fas fa-utensils)

You can add more categories anytime!

## ✨ Animations

Your website includes smooth animations:
- Menu cards slide up on page load
- Gallery images scale up smoothly
- Buttons have hover effects
- Smooth page transitions

All animations are CSS3 and mobile-optimized.

---

**Need more help?** See the full guides in the project documentation.

**Happy hosting!** 🎉
