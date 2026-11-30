# Samsung Product Showcase

## Project Title
Samsung Product Showcase Web Application

## Project Objective
Build a multi-page Django web application that demonstrates template inheritance, URL routing, view rendering, static asset handling, relational database models, and user authentication across a cohesive product showcase experience.

## Website Theme / Reference
Inspired by consumer electronics showcase storefronts, focusing on a **Samsung Product Showcase** featuring flagship devices across categories such as Smartphones, TV & Audio, and Home Appliances.

## Features and Page Descriptions
1. **Home Page (`/`):** Hero showcase banner, featured product categories, and highlighted products with direct navigation to the catalog and product details.
2. **Products Page (`/products/`):** Full product catalog with category filtering and links to individual product detail views.
3. **Product Detail Page (`/product/<int:pk>/`):** Displays product specifications, pricing, description, related items, and navigation back to the catalog or home page.
4. **Login Page (`/login/`):** Username/email and password form with CSRF protection, server-side validation, status messages, and links to Sign Up and Home.
5. **Sign Up Page (`/signup/`):** User registration form with required field validation, password confirmation matching, hashed password storage via Django authentication, and links to Login and Home.

## Navigation Flow
- **Home (`/`)** → click category card, hero CTA, or header link → **Products (`/products/`)**
- **Home (`/`)** or **Products (`/products/`)** → click a product card → **Product Detail (`/product/<pk>/`)**
- **Header / Auth links** → **Login (`/login/`)** ↔ **Sign Up (`/signup/`)**
- **Logo / Home link** on any page → returns to **Home (`/`)**

## Technologies Used
- **Backend:** Python, Django
- **Frontend:** HTML5, CSS3, FontAwesome
- **Database:** SQLite (`db.sqlite3`)

## Project Structure
```text
Samsung-Product-Showcase/
├── .venv/
├── .gitignore
├── LICENSE
├── README.md
└── Samsung_Showcase/
    ├── manage.py
    ├── Samsung_Showcase/
    │   ├── __init__.py
    │   ├── asgi.py
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    └── Samsung_App/
        ├── __init__.py
        ├── admin.py
        ├── apps.py
        ├── models.py
        ├── forms.py
        ├── views.py
        ├── urls.py
        ├── migrations/
        ├── templates/
        │   └── Samsung_App/
        │       ├── base.html
        │       ├── home.html
        │       ├── products.html
        │       ├── product_detail.html
        │       ├── login.html
        │       └── signup.html
        └── static/
            └── Samsung_App/
                └── css/
                    └── style.css
