import os
import shutil
import sys

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DJANGO_PROJECT = os.path.join(PROJECT_ROOT, "Samsung_Showcase")
sys.path.insert(0, PROJECT_ROOT)
sys.path.insert(0, DJANGO_PROJECT)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Samsung_Showcase.settings")

import django

django.setup()

from django.test import Client
from django.conf import settings

from Samsung_App.views import PRODUCTS

DOCS_DIR = os.path.join(PROJECT_ROOT, "docs")

if os.path.exists(DOCS_DIR):
    shutil.rmtree(DOCS_DIR)
os.makedirs(DOCS_DIR)

client = Client(HTTP_HOST="localhost")
routes = [
    ("/", "index.html"),
    ("/about/", "about/index.html"),
    ("/products/", "products/index.html"),
    ("/login/", "login/index.html"),
    ("/signup/", "signup/index.html"),
]

for slug in PRODUCTS:
    routes.append((f"/products/{slug}/", f"products/{slug}/index.html"))

for route, relative_output in routes:
    response = client.get(route)
    if response.status_code != 200:
        raise RuntimeError(f"Failed to export {route}: HTTP {response.status_code}")

    output_path = os.path.join(DOCS_DIR, relative_output)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "wb") as output:
        output.write(response.content)

static_source = os.path.join(DJANGO_PROJECT, "static")
static_output = os.path.join(DOCS_DIR, "static")
shutil.copytree(static_source, static_output)

print(f"Exported {len(routes)} pages to {DOCS_DIR}")
