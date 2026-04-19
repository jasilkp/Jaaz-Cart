# Jaaz Watches - Online Watch Store

A Django-based e-commerce platform converted from a general store to a premium online watch store.

## Features

- User authentication (login/register)
- Seller/Client module (seller registration + Seller Panel for product CRUD)
- Product catalog with categories (Men's Watches, Women's Watches, Smartwatches)
- Shopping cart functionality
- Product search
- Admin panel for managing products

## Watch-Specific Features

- Brand, movement type, strap material, and case size for each watch
- Curated watch products with detailed specifications

## Setup

1. Install Python and Django:
   ```bash
   pip install -r requirements.txt
   ```

2. Run migrations:
   ```bash
   python manage.py migrate
   ```

3. Load sample data:
   ```bash
   python manage.py loaddata product/fixtures/watches.json
   ```

4. Create superuser:
   ```bash
   python manage.py createsuperuser
   ```

5. Run the server:
   ```bash
   python manage.py runserver
   ```

Visit http://127.0.0.1:8000/ to browse the watch store.

## Admin Access

Go to http://127.0.0.1:8000/admin/ to manage products, categories, and users.

## Seller / Client Access

- Seller registration: http://127.0.0.1:8000/login/seller/register
- Seller Panel (after login): http://127.0.0.1:8000/seller/

## Next Steps

- Add payment integration (e.g., Stripe, PayPal)
- Implement filters by brand, price, movement
- Add user reviews and ratings
- Improve mobile responsiveness
- Add more sample products and images