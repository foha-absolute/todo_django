from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'deadline', 'is_done']
        widgets = {
            # нативный HTML-календарь в современных браузерах
            'deadline': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control',
                'placeholder': 'Выберите дату'
            }),
            'description': forms.Textarea(attrs={'rows':4}),
        }
