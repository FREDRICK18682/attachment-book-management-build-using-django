from django.shortcuts import render
from django.http import HttpResponse
from .forms import BookForm 
from django.shortcuts import render, redirect
from .models import Book

#create view
def create_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = BookForm()

    return render(request, 'create.html', {'form': form})

#list view

def book_list(request):
   book = Book.objects.all()
   return render(request, 'list.html', {'books':book}) 


#update view 
def update_book(request, pk):
    book = Book.objects.get(id=pk)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect('list')

    else:
        form = BookForm(instance=book)

    return render(request, 'update.html', {'form': form})
         

         #delete view
def delete_book(request, pk):
    book = Book.objects.get(id=pk)
    if request.method =="POST":
        book.delete()
    return redirect('list')
