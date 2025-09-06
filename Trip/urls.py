from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

from .views import tilni_ozgartirish

urlpatterns = [
    path('', views.index, name='index'),

     path('tilni_ozgartirish/<str:til_kodi>/', tilni_ozgartirish, name='tilni_ozgartirish'),


    path('place-detail/<int:id>', views.place_detail, name='place_detail'),
    path('restaurants/', views.restaurant, name='restaurants'),
    path('hotels/', views.hotel, name='hotels'),
    path('hotels/<int:id>', views.hotel_detail, name='hotel_detail'),
    path('restaurants/<int:id>', views.restaurant_detail, name='restaurant_detail'),

    path('tours/', views.tours_list, name='tours'),
    path('tours/create/', views.tour_create, name='tour_create'),
    path('tours/<int:id>/edit/', views.tour_edit, name='tour_edit'),
    path('tours/<int:id>/delete/', views.tour_delete, name='tour_delete'),
   
    path('expenses/', views.expenses_list, name='expenses_list'),
    path('expenses/create/', views.expense_create, name='expense_create'),
    path('expenses/<int:pk>/edit/', views.expense_edit, name='expense_edit'),
    path('expenses/<int:pk>/delete/', views.expense_delete, name='expense_delete'),

    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='trip/registeration/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),

    path('favourite/add/<int:place_id>/', views.add_to_favourites, name='add_to_favourites'),
    path('favourites/', views.favourite_places, name='favourites'),
    path('remove-favorite/<int:place_id>/', views.remove_favorite, name='remove_favorite'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)