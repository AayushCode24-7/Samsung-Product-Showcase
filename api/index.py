import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)
sys.path.insert(0, os.path.join(PROJECT_ROOT, "Samsung_Showcase"))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Samsung_Showcase.settings")

from django.core.wsgi import get_wsgi_application

app = get_wsgi_application()
