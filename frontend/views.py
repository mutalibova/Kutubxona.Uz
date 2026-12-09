from django.shortcuts import render, get_object_or_404
from .models import Book, Kitob

def splash(request):
    return render(request, 'splash.html')


def book_list(request):
    books = Book.objects.all()

    query = request.GET.get('q')
    if query:
        books = books.filter(title__icontains=query)

    category = request.GET.get('category')
    if category:
        books = books.filter(category=category)

    return render(request, 'base.html', {'books': books})



def kirish(request):
    return render(request, "kirish.html")


def home(request):
    books = Book.objects.all()
    return render(request, "home.html", {'books': books})


def sahifam(request):
    return render(request, "sahifam.html")



def nav(request):
    return render(request, "nav.html")

from django.shortcuts import render, get_object_or_404
from .models import Book
def pdf_view(request, id):
    book = get_object_or_404(Book, id=id)

    return render(request, 'kitob.html', {
        'book': book,
        'show_pdf': True
    })


from .models import Book

def mutolaa(request):
    books = Book.objects.filter(rrating__gt=4.8)
    return render(request, 'mutolaa.html', {'books': books})


from django.shortcuts import render
from .models import Kitob


def market(request):
    kitoblar = Kitob.objects.filter(faol=True)

    return render(request, "market.html", {
        "kitoblar": kitoblar
    })


def davra(request):
    return render(request, "davra.html")

def kitob_detail(request, id):
    book = get_object_or_404(Book, id=id)

    return render(request, 'kitob.html', {
        'book': book
    })




