from django import forms
from .models import Quote, Author

class QuoteForm(forms.ModelForm):
    class Meta: 
        model = Quote
        fields = ['text', 'author', 'date_added', 'is_featured']

class AuthorForm(forms.ModelForm):
    class Meta: 
        model = Author
        fields = ['name', 'is_famous']