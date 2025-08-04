
from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('save/', save_student, name='save_student' ),
    path('details/<int:pk>/', student_details, name='student_details' ),
    path('login/', login, name='login' ),
    path('signup/', signup, name='signup' ),
    path('test_token/', test_token, name='test_token' ),

]
