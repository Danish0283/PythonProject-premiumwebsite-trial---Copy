#!/usr/bin/env python3
"""
Database migration script to convert existing string categories to MenuCategory records.
Run this script if you're upgrading from an older version that had categories as strings.
"""

from app import create_app, db
from app.models import MenuItem, MenuCategory
import sys

def migrate_categories():
    """Migrate string categories to MenuCategory records"""
    
    app = create_app()
    
    with app.app_context():
        print("Starting category migration...")
        
        # Define default categories with icons
        default_categories = {
            'Pizza': {'icon': 'fas fa-pizza-slice', 'description': 'Classic Italian pizzas'},
            'Coffee': {'icon': 'fas fa-mug-hot', 'description': 'Premium coffee selections'},
            'Bistro': {'icon': 'fas fa-cutlery', 'description': 'Bistro specialties'},
        }
        
        # Get all unique categories from existing menu items
        print("\n1. Scanning existing menu items for categories...")
        items = MenuItem.query.all()
        existing_string_categories = set()
        
        for item in items:
            # Check if category is still a string (old format)
            if hasattr(item, 'category') and isinstance(item.category, str):
                existing_string_categories.add(item.category)
        
        if not existing_string_categories:
            print("   No string categories found. Database may already be migrated.")
        else:
            print(f"   Found {len(existing_string_categories)} unique categories:")
            for cat in existing_string_categories:
                print(f"   - {cat}")
        
        # Create MenuCategory records if they don't exist
        print("\n2. Creating MenuCategory records...")
        category_map = {}
        
        # First, ensure all default categories exist
        for cat_name, cat_info in default_categories.items():
            existing = MenuCategory.query.filter_by(name=cat_name).first()
            if existing:
                category_map[cat_name] = existing.id
                print(f"   ✓ Category '{cat_name}' already exists (ID: {existing.id})")
            else:
                new_category = MenuCategory(
                    name=cat_name,
                    description=cat_info['description'],
                    icon=cat_info['icon'],
                    display_order=list(default_categories.keys()).index(cat_name)
                )
                db.session.add(new_category)
                db.session.flush()
                category_map[cat_name] = new_category.id
                print(f"   + Created category '{cat_name}' (ID: {new_category.id})")
        
        # Create any additional categories found
        display_order = len(default_categories)
        for cat_name in sorted(existing_string_categories):
            if cat_name not in category_map:
                new_category = MenuCategory(
                    name=cat_name,
                    description=f'{cat_name} items',
                    icon='fas fa-star',
                    display_order=display_order
                )
                db.session.add(new_category)
                db.session.flush()
                category_map[cat_name] = new_category.id
                print(f"   + Created category '{cat_name}' (ID: {new_category.id})")
                display_order += 1
        
        db.session.commit()
        
        # Update MenuItem records to use category_id
        print("\n3. Updating menu items with category IDs...")
        updated_count = 0
        
        for item in items:
            if hasattr(item, 'category') and isinstance(item.category, str):
                old_category = item.category
                if old_category in category_map:
                    item.category_id = category_map[old_category]
                    updated_count += 1
        
        if updated_count > 0:
            db.session.commit()
            print(f"   ✓ Updated {updated_count} menu items")
        else:
            print("   No menu items needed updating")
        
        print("\n✓ Migration completed successfully!")
        print(f"\nSummary:")
        print(f"  - Total categories created/verified: {len(category_map)}")
        print(f"  - Total menu items updated: {updated_count}")
        print(f"\nYour admin panel now has a 'Categories' menu item where you can manage categories.")

if __name__ == '__main__':
    try:
        migrate_categories()
    except Exception as e:
        print(f"\n✗ Migration failed with error:")
        print(f"  {str(e)}")
        sys.exit(1)
