from  django.urls import path
from .views import create_book, update_book, book_list, delete_book

urlpatterns = [
    path('', book_list, name='list'),
    path('create/', create_book, name="create"),
    path('update/<int:pk>/', update_book, name="update"),
    path('delete/<int:pk>/', delete_book, name="delete")

]