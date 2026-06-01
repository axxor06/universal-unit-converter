from django.urls import path
from . import views

app_name = 'converter'

urlpatterns = [
    path('', views.home, name='home'),
    path('convert/<str:category>/', views.convert_view, name='convert'),
    path('api/convert/', views.api_convert, name='api_convert'),
    path('api/currency-rates/', views.currency_rates, name='currency_rates'),
]
