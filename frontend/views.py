
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import user_passes_test
from django.forms import modelform_factory
from django.contrib import messages

from .models import Book, Kitob


def admin_check(user):
    return user.is_authenticated and user.is_staff


admin_required = user_passes_test(
    admin_check,
    login_url='/admin-panel/'
)


# LOGIN VA ADMIN PANEL

def admin_panel(request):
    if request.user.is_authenticated and request.user.is_staff:
        return admin_dashboard(request)

    error = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_panel')

        error = 'Login yoki parol noto‘g‘ri!'

    return render(request, 'admin_panel.html', {
        'login_page': True,
        'login_error': error
    })


@admin_required
def admin_dashboard(request):
    context = admin_context()
    return render(request, 'admin_panel.html', context)


# BOSHQA SAHIFALAR

def splash(request):
    return render(request, 'splash.html')


def book_list(request):
    books = Book.objects.all()

    query = request.GET.get('q')
    if query:
        books = books.filter(nomi__icontains=query)

    category = request.GET.get('category')
    if category:
        books = books.filter(kategoriya=category)

    return render(request, 'base.html', {'books': books})


def kirish(request):
    return render(request, 'kirish.html')


def home(request):
    books = Book.objects.all()
    return render(request, 'home.html', {'books': books})


def sahifam(request):
    return render(request, 'sahifam.html')


def nav(request):
    return render(request, 'nav.html')


def pdf_view(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, 'kitob.html', {
        'book': book,
        'show_pdf': True
    })


def mutolaa(request):
    books = Book.objects.filter(rrating__gt=4.8)
    return render(request, 'mutolaa.html', {'books': books})


def market(request):
    kitoblar = Kitob.objects.filter(faol=True)
    return render(request, 'market.html', {'kitoblar': kitoblar})


def davra(request):
    return render(request, 'davra.html')


def kitob_detail(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, 'kitob.html', {'book': book})


# ADMIN MODELLAR

ADMIN_MODELS = {
    'book1': {'model': Book, 'title': 'Book1'},
    'kitob': {'model': Kitob, 'title': 'Kitob'}
}


def admin_context():
    return {
        'books': Book.objects.all().order_by('-pk'),
        'kitoblar': Kitob.objects.all().order_by('-pk'),
        'book_count': Book.objects.count(),
        'kitob_count': Kitob.objects.count(),
    }


@admin_required
def admin_add(request, kind):
    config = ADMIN_MODELS.get(kind)

    if not config:
        messages.error(request, 'Bo‘lim topilmadi!')
        return redirect('admin_panel')

    model = config['model']
    FormClass = modelform_factory(model, fields='__all__')

    if request.method == 'POST':
        form = FormClass(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, 'Kitob muvaffaqiyatli qo‘shildi!')
            return redirect('admin_panel')
    else:
        form = FormClass()

    context = admin_context()
    context.update({
        'form': form,
        'form_title': config['title'] + ' — kitob qo‘shish',
    })

    return render(request, 'admin_panel.html', context)


@admin_required
def admin_edit(request, kind, pk):
    config = ADMIN_MODELS.get(kind)

    if not config:
        return redirect('admin_panel')

    model = config['model']
    obj = get_object_or_404(model, pk=pk)

    FormClass = modelform_factory(model, fields='__all__')

    if request.method == 'POST':
        form = FormClass(request.POST, request.FILES, instance=obj)

        if form.is_valid():
            form.save()
            messages.success(request, 'Kitob ma’lumoti yangilandi!')
            return redirect('admin_panel')
    else:
        form = FormClass(instance=obj)

    context = admin_context()
    context.update({
        'form': form,
        'form_title': config['title'] + ' — tahrirlash',
    })

    return render(request, 'admin_panel.html', context)


@admin_required
def admin_delete(request, kind, pk):
    config = ADMIN_MODELS.get(kind)

    if not config:
        return redirect('admin_panel')

    obj = get_object_or_404(config['model'], pk=pk)

    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Kitob o‘chirildi!')

    return redirect('admin_panel')
