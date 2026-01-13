from django.apps import AppConfig

class QuizConfig(AppConfig):
    name = 'quiz'
    verbose_name = 'Quiz'

    def ready(self):
        # Import only the safe translation file
        from . import translation
