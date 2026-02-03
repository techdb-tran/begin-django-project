from django import forms
from .models import Todo
class PersonForm(forms.Form):
    name = forms.CharField(label='Your Name', required=True, max_length=100)
    age = forms.IntegerField(label='Your Age', required=True)
    job = forms.CharField(label='Your Job', required=True, max_length=100)

class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ['title', 'description', 'completed', 'deadline', 'importance']

        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }