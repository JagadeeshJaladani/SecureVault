from django.urls import path
from . import views

urlpatterns = [
    path('',                        views.vault_home,         name='vault_home'),
    path('create/',                 views.create_secret,      name='create_secret'),
    path('<uuid:pk>/',              views.view_secret,        name='view_secret'),
    path('<uuid:pk>/delete/',       views.delete_secret,      name='delete_secret'),
    path('<uuid:pk>/share/',        views.create_share_link,  name='create_share_link'),
    path('shared/<uuid:token>/',    views.view_shared_secret, name='view_shared_secret'),
]