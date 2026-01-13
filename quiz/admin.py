from django import forms
from django.contrib import admin
from django.contrib.admin.widgets import FilteredSelectMultiple
from django.utils.translation import gettext_lazy as _

from .models import (
    Quiz,
    Progress,
    Question,
    MCQuestion,
    Choice,
    EssayQuestion,
    Sitting,
)

# -------------------------
# Inline for choices
# -------------------------
class ChoiceInline(admin.TabularInline):
    model = Choice


# -------------------------
# Quiz Admin (NO TRANSLATION)
# -------------------------
class QuizAdminForm(forms.ModelForm):
    questions = forms.ModelMultipleChoiceField(
        queryset=Question.objects.all().select_subclasses(),
        required=False,
        label=_("Questions"),
        widget=FilteredSelectMultiple(verbose_name=_("Questions"), is_stacked=False),
    )

    class Meta:
        model = Quiz
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields["questions"].initial = (
                self.instance.question_set.all().select_subclasses()
            )

    def save(self, commit=True):
        quiz = super().save(commit=False)
        quiz.save()
        quiz.question_set.set(self.cleaned_data["questions"])
        self.save_m2m()
        return quiz


class QuizAdmin(admin.ModelAdmin):
    form = QuizAdminForm
    list_display = ("title", "category", "timestamp")


# -------------------------
# MC Question Admin (NORMAL ADMIN)
# -------------------------
class MCQuestionAdmin(admin.ModelAdmin):
    list_display = ("content",)
    fieldsets = [
        ("Question Info", {"fields": ("content", "explanation", "quiz", "choice_order")}),
    ]

    search_fields = ("content", "explanation")
    filter_horizontal = ("quiz",)

    inlines = [ChoiceInline]


# -------------------------
# Essay Question Admin
# -------------------------
class EssayQuestionAdmin(admin.ModelAdmin):
    list_display = ("content",)
    fields = ("content", "quiz", "explanation")
    search_fields = ("content", "explanation")
    filter_horizontal = ("quiz",)


# -------------------------
# Progress Admin
# -------------------------
class ProgressAdmin(admin.ModelAdmin):
    search_fields = ("user__username", "score")


# -------------------------
# Registering everything
# -------------------------
admin.site.register(Quiz, QuizAdmin)
admin.site.register(MCQuestion, MCQuestionAdmin)
admin.site.register(Progress, ProgressAdmin)
admin.site.register(EssayQuestion, EssayQuestionAdmin)
admin.site.register(Sitting)
