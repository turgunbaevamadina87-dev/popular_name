from django.urls import path
from .views import NameListCreateView, NameDetailView
from .views import like_name,index,top_10_names

urlpatterns = [
    path('names/', NameListCreateView.as_view()),
    path('names/<int:pk>/', NameDetailView.as_view()),
    path('names/<int:pk>/like/', like_name),
    path('', index),
    path('api/names/top10/', top_10_names),
]