from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('rider/', views.rider_dashboard, name='rider_dashboard'),
    path('driver/', views.driver_dashboard, name='driver_dashboard'),
    path('request/', views.ride_request, name='ride_request'),
    path('ride/<int:ride_id>/', views.ride_detail, name='ride_detail'),
    path('ride/<int:ride_id>/action/<str:action>/', views.ride_action, name='ride_action'),

]
