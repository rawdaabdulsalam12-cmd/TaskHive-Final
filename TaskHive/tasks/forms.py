from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Task, Bid


class TaskForm(forms.ModelForm):
    """Form used when a logged-in user posts a new task."""

    class Meta:
        model = Task
        # We do NOT include created_by / status / created_at here because
        # those are set automatically in the view, not typed by the user.
        fields = ['title', 'description', 'category', 'budget']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
        }


class BidForm(forms.ModelForm):
    """Form used when a freelancer places a bid on a task."""

    class Meta:
        model = Bid
        fields = ['amount', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4}),
        }


class RegisterForm(UserCreationForm):
    """
    Extends Django's built-in UserCreationForm to also ask for an email,
    while keeping all the secure password validation/hashing for free.
    """

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
