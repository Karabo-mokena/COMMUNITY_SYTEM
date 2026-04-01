from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # 👈 homepage
    path('report/', views.report_issue, name='report'),
    path('track/', views.track_issues, name='track'),
]