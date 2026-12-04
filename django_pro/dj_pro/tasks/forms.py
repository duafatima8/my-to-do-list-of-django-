from django import forms
from .models import Task

class Taskform(forms.ModelForm):

    class Meta:
        model = Task

        fields = [ 'title', 'description']

        widgets = {
            'title' : forms.TextInput(attrs={
                'placeholder': 'Enter your title',
                'class' : 'form-control'
            }),

            'discription': forms.Textarea(attrs={
                'placeholder' : 'Enter description',
                'rows' : 3,
                'class': 'form-control'
            }),
        }
