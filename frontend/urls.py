
from django.urls import path
from . import views

urlpatterns = [
    path('', views.splash, name='splash'),
    path('home/', views.home, name='home'),
    path('book_list/', views.book_list, name='book_list'),
    path('kirish/', views.kirish, name='kirish'),
    path('sahifam/', views.sahifam, name='sahifam'),
    path('nav/', views.nav, name='nav'),
    path('mutolaa/', views.mutolaa, name='mutolaa'),
    path('market/', views.market, name='market'),
    path('davra/', views.davra, name='davra'),

    path('kitob/<int:id>/', views.kitob_detail, name='kitob_detail'),
    path('pdf/<int:id>/', views.pdf_view, name='pdf_view'),

    path('admin-panel/', views.admin_panel, name='admin_panel'),

    path('admin-panel/add/<str:kind>/', views.admin_add, name='admin_add'),

    path('admin-panel/edit/<str:kind>/<int:pk>/', views.admin_edit, name='admin_edit'),

    path('admin-panel/delete/<str:kind>/<int:pk>/', views.admin_delete, name='admin_delete'),
]
