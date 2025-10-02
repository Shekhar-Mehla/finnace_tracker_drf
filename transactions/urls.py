from django.urls import path
from .views import RegisterTransactionView

urlpatterns = [
    
    path('', RegisterTransactionView.as_view()),

    
]