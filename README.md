Samsung Product Showcase
A multi-page Django web application showcasing Samsung products across categories such as smartphones, TVs and audio, and home appliances. The project demonstrates Django templates, URL routing, database-backed product pages, static assets, and user authentication.

Features
Home page — Hero banner, featured categories, and highlighted products.
Product catalog — Browse products and explore category options.
Product details — View descriptions, specifications, pricing, and related items.
User authentication — Sign up and log in with server-side validation and Django’s password hashing.
Responsive styling — Custom CSS with Font Awesome icons.
GitHub Pages deployment support — Includes a workflow and export script for the showcase deployment.
Pages
Page	Route	Description
Home	/	Featured products, categories, and links into the catalog
Products	/products/	Product catalog
Product details	/product/<int:pk>/	Product information and related items
Log in	/login/	User login form
Sign up	/signup/	Account registration form
Tech Stack
Backend: Python, Django
Frontend: HTML, CSS, JavaScript, Font Awesome
Database: SQLite
Deployment support: GitHub Actions and export_to_pages.py
Getting Started
Prerequisites
Python 3
pip
Install and run locally
Bash


git clone https://github.com/AayushCode24-7/Samsung-Product-Showcase.git
cd Samsung-Product-Showcase

python -m venv .venv
source .venv/bin/activate
On Windows, activate the virtual environment with:

Powershell


.venv\Scripts\Activate.ps1
Install the project dependencies:

Bash


pip install -r requirements.txt
Apply database migrations and start the development server:

Bash


python manage.py migrate
python manage.py runserver
Open http://127.0.0.1:8000/ in your browser.

Project Structure
Text


Samsung-Product-Showcase/
├── Samsung_Showcase/
│   ├── manage.py
│   ├── Samsung_Showcase/    # Django project settings and URL configuration
│   └── Samsung_App/         # App code, templates, and static assets
├── .github/workflows/       # Deployment workflow
├── docs/                    # Project documentation
├── requirements.txt
├── export_to_pages.py
└── README.md
Authentication
The sign-up and login pages use Django authentication. Registration validates required fields and password confirmation; passwords are stored using Django’s built-in password hashing.

Deployment
The repository includes a GitHub Actions workflow and export_to_pages.py for GitHub Pages deployment. GitHub Pages serves static files and does not run Django, so the deployed showcase may not support server-side features such as database-backed product pages or authentication.

Contributing
Contributions are welcome. Fork the repository, create a branch for your change, and open a pull request with a concise description of what you updated.

License
See the LICENSE file for licensing details.
