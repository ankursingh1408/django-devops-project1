from modeltranslation.translator import register, TranslationOptions
from .models import Quiz

@register(Quiz)
class QuizTranslationOptions(TranslationOptions):
    fields = ("title", "description")
