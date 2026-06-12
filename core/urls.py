from django.urls import path
from .views import *

urlpatterns = [

    path('otlar/', OtListView.as_view(), name='ot-list'),
    path('otlar/add/', OtCreateView.as_view(), name='ot-add'),
    path('otlar/delete/<int:pk>/', OtDeleteView.as_view(), name='ot-delete'),

    path('mebellar/', MebelListView.as_view(), name='mebel-list'),
    path('mebellar/add/', MebelCreateView.as_view(), name='mebel-add'),
]