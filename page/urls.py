from django.urls import path
from .views import ReposStatsAPIView, ReposByLanguageStatsAPIView

urlpatterns = [
    path('stats/overall/', ReposStatsAPIView.as_view(), name='repos-stats'),
    path('stats/by-language/', ReposByLanguageStatsAPIView.as_view(), name='repos-by-language'),
]
