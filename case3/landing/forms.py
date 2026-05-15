from django import forms
from .models import UserName

class UserNameForm(forms.ModelForm):
    class Meta:
        model = UserName
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'name-input',
                'placeholder': 'Введите ваше имя...',
                'id': 'name-input'
            })
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not name or name.strip() == '':
            raise forms.ValidationError('Пожалуйста, введите ваше имя!')
        if len(name) > 100:
            raise forms.ValidationError('Имя не может быть длиннее 100 символов!')
        return name.strip()
