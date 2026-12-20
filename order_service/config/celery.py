import os

from celery import Celery

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",   # if none exist
    "config.settings",   # set project.settings as setting.env
)

app = Celery("order_service")   # any name

app.config_from_object(
    "django.conf:settings",  # settings from
    namespace="CELERY",      # starts with CELERY
)

app.autodiscover_tasks()    # no pre-registration needed