from django import forms
from .models import SnsPost

class PostForm(forms.ModelForm):
    class Meta:
        model = SnsPost

        fields = ('content', )

        widgets = {
            'content': forms.Textarea(attrs={'placeholder': '入力欄'}) ,
        }