from django.urls import path
from django.contrib import admin
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('courses/', views.courses_page, name='courses'),
    path('teachers/', views.teachers_page, name='teachers'),
    path('reviews/', views.reviews_page, name='reviews'),
    path('contacts/', views.contacts_page, name='contacts'),

    path('enroll/', views.enroll, name='enroll'),
    path('add-review/', views.add_review, name='add_review'),
    path('send-message/', views.send_message, name='send_message'),
]