

from django.apps import AppConfig

class MusabappConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'musabapp'

    def ready(self):
        import musabapp.signals


