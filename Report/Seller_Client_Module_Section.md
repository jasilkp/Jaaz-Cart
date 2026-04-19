# Seller / Client Module (Report Insert)

Use this section to fill the missing **Seller/Client** part in your report.

**Where to insert:** Chapter 5 (System Implementation) → Section 5.2 (Module Description), after the **Search Module** description.

## Admin Module

The Admin Module provides secure back-office control over the entire Jaaz Watches platform through Django’s built-in administration site at `/admin/`. After logging in with an authorized superuser/staff account, the administrator can create and manage product categories, add new watch products, update existing product details (price, stock, brand, movement, strap, case size, images, etc.), and remove products that are no longer available. Django authentication and permissions ensure that only authorized users can access these capabilities.

In this project, product and category administration is implemented using Django Admin registrations (for example, configuring list views, editable fields, and slug prepopulation).

## Seller / Client Module

The Seller/Client Module focuses on inventory management for vendors. In a complete multi-vendor e-commerce system, this module typically allows a seller to log in, add new product listings, edit product specifications, update stock and pricing, and remove listings when a product is discontinued. It also enforces access control so sellers can manage only their own products.

In this mini-project implementation, a dedicated Seller Panel is provided at `/seller/`. Sellers can register using `/login/seller/register` and then manage their own inventory through the Seller Panel (add, update, delete, and maintain stock/availability for their listings). To support a multi-vendor approach, each product record stores an optional owner reference (`seller`) so that a seller can only edit/delete products they created.

The Django admin interface (`/admin/`) remains available for the administrator for overall platform control (categories, products, and user management).
