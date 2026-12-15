from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Book
from .forms import BookForm

# Display books
def home(request):
    book_list = Book.objects.all().order_by('id')

    paginator = Paginator(book_list, 5)
    page_number = request.GET.get('page')
    books = paginator.get_page(page_number)

    return render(request, 'books/home.html', {'books': books})

# Add book
def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BookForm()

    return render(request, 'books/add_book.html', {'form': form})

# Edit book
def edit_book(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BookForm(instance=book)

    return render(request, 'books/edit_book.html', {
        'form': form
    })

# Delete book
def delete_book(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()

    return redirect('home')