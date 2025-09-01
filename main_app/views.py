from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.models import User 
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from .models import Quote, Author
from .forms import QuoteForm, AuthorForm

# FBV for landing page
def home(request):
    return render(request, 'home.html')

# CBV 
class QuoteListView(ListView):
    model = Quote
    template_name = "quotes/quotes_list.html"
    context_object_name = "quotes"

class QuoteDetailView(DetailView):
    model = Quote
    template_name = "quotes/quote_detail.html"
    context_object_name = "quote"

class QuoteCreateView(LoginRequiredMixin, CreateView):
    model = Quote
    form_class = QuoteForm
    template_name = "quotes/quote_create_form.html"

    def get_success_url(self):
        return reverse("quote_detail", kwargs={"pk": self.object.pk})
    
class QuoteUpdateView(LoginRequiredMixin, UpdateView):
    model = Quote
    form_class = QuoteForm
    template_name = "quotes/quote_create_form.html"

    def get_success_url(self):
        return reverse("quote_detail", kwargs={"pk":self.object.pk})
    
class QuoteDeleteView(LoginRequiredMixin, DeleteView):
    model = Quote
    success_url = reverse_lazy("quotes-list")

# Author
class AuthorCreateView(LoginRequiredMixin, CreateView):
    model = Author
    form_class = AuthorForm
    template_name = "authors/author_form.html"

    def get_success_url(self):
        return reverse("author_detail", kwargs={"pk": self.object.pk})

class AuthorListView(ListView):
    model = Author
    template_name = "authors/authors_list.html"
    context_object_name = "authors"

class AuthorDetailView(DetailView):
    model = Author
    template_name = "authors/author_detail.html"
    context_object_name = "author"

class AuthorUpdateView(LoginRequiredMixin, UpdateView):
    model = Author
    form_class = AuthorForm
    template_name = "authors/author_form.html"

    def get_success_url(self):
        return reverse("author_detail", kwargs={"pk": self.object.pk})
    
class AuthorDeleteView(LoginRequiredMixin, DeleteView):
    model = Author
    success_url = reverse_lazy("authors-list")

# User
class SignUpView(CreateView):
    model = User
    form_class = UserCreationForm
    success_url = reverse_lazy("login")
    template_name = 'registration/sign-up.html'
