#!/bin/bash
set -e

python -m pip install -r requirements.txt
python Samsung_Showcase/manage.py collectstatic --noinput
python Samsung_Showcase/manage.py migrate --noinput
