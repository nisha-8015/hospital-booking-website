from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home.html'),
    path('about/', views.about, name='about.html'),
    path('dept/',views.dept,name='dept.html'),
    path('doc/',views.doct,name='doc.html'),
    path('contact/',views.con,name='contact.html'),
    path('contact_success/',views.suc,name='contact_success.html'),
    path('appointment/', views.book_appointment, name='appointment.html'),
    path('opp/', views.opp, name='opp.html'),
]


