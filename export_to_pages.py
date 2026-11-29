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
    content = response.content.decode("utf-8")
    content = content.replace('href="/', 'href="/Samsung-Product-Showcase/')
    content = content.replace('src="/', 'src="/Samsung-Product-Showcase/')
    content = content.replace('action="/', 'action="/Samsung-Product-Showcase/')

    with open(output_path, "w", encoding="utf-8") as output:
        output.write(content)

static_source = os.path.join(DJANGO_PROJECT, "static")
static_output = os.path.join(DOCS_DIR, "static")
shutil.copytree(static_source, static_output)

with open(os.path.join(DOCS_DIR, "404.html"), "w", encoding="utf-8") as fallback:
    with open(os.path.join(DOCS_DIR, "index.html"), encoding="utf-8") as index:
        fallback.write(index.read())

with open(os.path.join(DOCS_DIR, "_config.yml"), "w", encoding="utf-8") as config:
    config.write('title: Samsung Product Showcase\nbaseurl: "/Samsung-Product-Showcase"\n')

print(f"Exported {len(routes)} pages to {DOCS_DIR}")
