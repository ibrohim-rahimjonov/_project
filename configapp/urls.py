from django.urls import path
from .views import *
from config import settings

urlpatterns = [
    # path('index/',index,name='home'),
    path('',HomeNews.as_view(),name='home'),
    path('',NewsByCategory.as_view(),name='category'),

    path('add_category/',add_category,name='add_category'),
    path('add_news/',add_news,name='add_news'),
    # path('category/<int:pk>',category, name='category'),


]