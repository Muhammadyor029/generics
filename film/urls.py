from django.urls import path
from .views import FilmListCreateAPIView, KinoDetailMixinView,  KinoGenericAPIView, KinoDetailAPIView
urlpatterns = [
    
    path('films/', FilmListCreateAPIView.as_view(), name='film-list'),

    
    path('films/<int:pk>/', KinoDetailMixinView.as_view(), name='film-detail'),

    
    path('kinolar/', KinoGenericAPIView.as_view(), name='kino-list'),
    path('kinolar/<int:pk>/', KinoDetailAPIView.as_view(), name='kino-detail'),
]