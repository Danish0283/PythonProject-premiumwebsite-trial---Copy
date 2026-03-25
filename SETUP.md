# 🚀 CHIARO - Setup & Installation Guide

## Quick Start (5 minutes)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python main.py
```

### Step 3: Access the Website
- **Frontend:** http://localhost:5000
- **Admin Panel:** http://localhost:5000/admin/login
- **Default Admin:** username: `admin` | password: `Chiaro@2026`

---

## 📋 Detailed Setup Instructions

### Windows Users

1. **Open Command Prompt** in the project directory
   ```bash
   cd "D:\PythonProject premiumwebsite trial"
   ```

2. **Install Python packages**
   ```bash
   pip install -r requirements.txt
   ```
   
   If you get errors, try:
   ```bash
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

3. **Run the app**
   ```bash
   python main.py
   ```

4. **Open browser** and go to: http://localhost:5000

### Mac/Linux Users

1. **Open Terminal** in the project directory
   ```bash
   cd "path/to/PythonProject premiumwebsite trial"
   ```

2. **Create virtual environment** (optional but recommended)
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Mac/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**
   ```bash
   python main.py
   ```

5. **Open browser** and go to: http://localhost:5000

---

## 🎯 First Steps After Installation

### 1. Login to Admin Panel
- URL: http://localhost:5000/admin/login
- Username: `admin`
- Password: `Chiaro@2026`

### 2. Add Your First Menu Item
- Go to: Admin Dashboard → Menu Items → Add Item
- Fill in:
  - Name: e.g., "Margherita Pizza"
  - Category: Pizza
  - Description: e.g., "Fresh mozzarella, basil, tomato"
  - Price: e.g., 299
  - Image: Upload a pizza image
- Click Save

### 3. Add Gallery Images
- Go to: Admin Dashboard → Gallery → Upload Image
- Select image type: Interior/Food/Ambiance
- Upload your restaurant photos
- Click Upload

### 4. Test Features
- Browse menu: http://localhost:5000/menu
- View gallery: http://localhost:5000/gallery
- Try booking table: http://localhost:5000/book-table
- Send contact message: http://localhost:5000/contact

---

## 🔧 Configuration

### Change Admin Credentials
Edit `config.py`:
```python
ADMIN_USERNAME = 'your_username'
ADMIN_PASSWORD = 'your_password'
```

Then restart the app.

### Change Restaurant Details
Edit footer in `app/templates/base.html`:
- Address: Jagatpura, Jaipur
- Phone: +91-9999-XXXX-XX
- Hours: Mon - Fri: 10:00 AM - 11:00 PM
- Social media links

### Enable/Disable Features
In `app/routes.py` and `app/templates/`, you can:
- Comment out unwanted routes
- Hide menu categories
- Modify CTAs and buttons

---

## 📊 Database Management

### View Database
The SQLite database is automatically created at: `chiaro.db`

### Reset Database
If you want to start fresh:
1. Delete `chiaro.db` file
2. Restart the app
3. New database will be created automatically

### Backup Database
Copy `chiaro.db` to a safe location regularly

---

## 🐛 Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Solution:** Reinstall dependencies
```bash
pip install -r requirements.txt --force-reinstall
```

### Issue: "Address already in use"
**Solution:** Change port in `main.py`
```python
app.run(port=5001)  # Use 5001 instead of 5000
```

### Issue: Images not displaying
**Solution:** Ensure images are in correct folder
```
app/static/uploads/menu/  (for menu items)
app/static/uploads/gallery/  (for gallery)
```

### Issue: Admin login not working
**Solution:** 
1. Delete `chiaro.db`
2. Restart app
3. Login with: admin / Chiaro@2026

### Issue: Port 5000 not opening in browser
**Solution:** Try these URLs:
- http://127.0.0.1:5000
- http://0.0.0.0:5000
- http://localhost:5000

---

## 📱 Testing on Mobile

### Local Network Testing
Find your computer's IP address:

**Windows:**
```bash
ipconfig
```
Look for IPv4 Address (e.g., 192.168.x.x)

**Mac/Linux:**
```bash
ifconfig
```

Then on mobile phone, visit: `http://192.168.x.x:5000`

---

## 🎨 Customization

### Change Colors
Edit `app/static/css/style.css` (Line 1-20):
```css
:root {
    --primary-dark: #0F0F0F;
    --secondary-beige: #F5E6D3;
    --accent-green: #6B705C;
    --highlight-gold: #D4AF37;
}
```

### Change Restaurant Name
1. Edit `app/templates/base.html` - Logo
2. Edit `config.py` - Window title
3. Edit footer - Restaurant name

### Add Social Media Links
Edit `app/templates/base.html` in footer section:
```html
<a href="https://instagram.com/yourpage">
    <i class="fab fa-instagram"></i>
</a>
```

---

## 📁 File Structure Quick Reference

```
├── main.py ..................... Run this file to start
├── config.py ................... Settings & credentials
├── requirements.txt ............ Dependencies
├── README.md ................... Full documentation
│
├── app/
│   ├── __init__.py ............ Flask app creation
│   ├── models.py .............. Database tables
│   ├── forms.py ............... Form definitions
│   ├── routes.py .............. Website pages
│   ├── admin.py ............... Admin panel
│   ├── templates/ ............. HTML files
│   └── static/
│       ├── css/ ............... Stylesheets
│       ├── js/ ................ JavaScript
│       └── uploads/ ........... Images (auto-created)
│
└── chiaro.db ................... Database (auto-created)
```

---

## 🚀 Next Steps

1. **Add your restaurant logo** to `/app/static/images/`
2. **Customize colors** in CSS
3. **Add menu items** via admin panel
4. **Upload gallery images**
5. **Update contact information**
6. **Set up email notifications** (optional)
7. **Deploy to web server** (Heroku, AWS, etc.)

---

## 📞 Need Help?

### Common Questions

**Q: How do I change the admin password?**
A: Edit `config.py` → ADMIN_PASSWORD, then delete `chiaro.db` and restart

**Q: Where are uploaded images stored?**
A: In `app/static/uploads/` folder (auto-created)

**Q: How do I backup my data?**
A: Copy the `chiaro.db` file to a safe location

**Q: Can I change the website colors?**
A: Yes! Edit `app/static/css/style.css` colors at the top

**Q: How do I deploy to the internet?**
A: Follow the Deployment section in README.md

---

## ✅ Installation Checklist

- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Main app runs without errors (`python main.py`)
- [ ] Website loads at http://localhost:5000
- [ ] Admin panel accessible at http://localhost:5000/admin/login
- [ ] Can add menu items via admin panel
- [ ] Can upload gallery images
- [ ] Can view website on mobile (via local IP)

---

**🎉 Installation complete! Your Chiaro website is ready to use.**

For detailed information, see `README.md`

*Happy serving! ☕🍕*

