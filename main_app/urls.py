from django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path('quotes/', views.QuoteListView.as_view(), name="quotes-list"),
    path('quotes/new', views.QuoteCreateView.as_view(), name="quote-create"),
    path('quotes/<int:pk>/', views.QuoteDetailView.as_view(), name = "quote_detail"),
    path("quotes/<int:pk>/edit/", views.QuoteUpdateView.as_view(), name="quote_update"),
    path("quotes/<int:pk>/delete/", views.QuoteDeleteView.as_view(), name="quote_delete"),

    #Authors
    path('authors/new', views.AuthorCreateView.as_view(), name="author-create"),
    path('authors/', views.AuthorListView.as_view(), name="authors-list"),
    path('authors/<int:pk>/', views.AuthorDetailView.as_view(), name = "author_detail"),
    path("authors/<int:pk>/edit/", views.AuthorUpdateView.as_view(), name="author_update"),
    path("authors/<int:pk>/delete/", views.AuthorDeleteView.as_view(), name="author_delete"),

    path("auth/signup",views.SignUpView.as_view(), name="signup"),

]
