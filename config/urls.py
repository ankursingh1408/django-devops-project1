from django.contrib import admin
from django.urls import path, include
from django.conf.urls.i18n import i18n_patterns
from django.views.i18n import JavaScriptCatalog

urlpatterns = [
    # Add this OUTSIDE i18n_patterns
    path("jsi18n/", JavaScriptCatalog.as_view(), name="javascript-catalog"),

    path("i18n/", include("django.conf.urls.i18n")),
]

urlpatterns += i18n_patterns(
    path('admin/', admin.site.urls),
    path('', include("core.urls")),
    path('accounts/', include("accounts.urls")),
    path('course/', include("course.urls")),
    path('quiz/', include("quiz.urls")),
    path('payments/', include("payments.urls")),
    path('search/', include("search.urls")),
)
