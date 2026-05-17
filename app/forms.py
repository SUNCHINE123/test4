"""
Definition of forms.
"""

from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.utils.translation import gettext_lazy as _
from django.db import models

from .models import Comment
from django.contrib.auth.models import User

from .models import Blog



class BootstrapAuthenticationForm(AuthenticationForm):
    """Authentication form which uses boostrap CSS."""
    username = forms.CharField(max_length=254,
                               widget=forms.TextInput({
                                   'class': 'form-control',
                                   'placeholder': 'User name'}))
    password = forms.CharField(label=_("Password"),
                               widget=forms.PasswordInput({
                                   'class': 'form-control',
                                   'placeholder':'Password'}))

class AnketaForm(forms.Form):
    name = forms.CharField(label='Ваше имя', min_length=2, max_length=100) 

    email = forms.EmailField(label='Ваша почта', min_length=4) 

    rating = forms.ChoiceField(label='Оцените сайт', choices=(
        ('1', '1'),
        ('2', '2'),
        ('3', '3'),
        ('4', '4'),
        ('5', '5')), widget=forms.RadioSelect)
     
    like = forms.MultipleChoiceField(label='Что понравилось?', choices=(
        ('Дизайн', 'Дизайн'),
        ('Содержание', 'Содержание'),
        ('Автор', 'Автор')), widget=forms.CheckboxSelectMultiple, required=False)

    online = forms.ChoiceField(label='Как часто пользуетесь сайтом?', choices=(
        ('Каждый день', 'Каждый день'),
        ('Каждый час', 'Каждый час'),
        ('Каждую минуту', 'Каждую минуту')), required=False)

    message = forms.CharField(label='Сообщение автору сайта', widget=forms.Textarea, required=False)

class CommentForm (forms.ModelForm):

     class Meta:

        model = Comment # используемая модель

        fields = ('text',) # требуется заполнить только поле text

        labels = {'text': "Комментарий"} # метка к полю формы text


class BlogForm(forms.ModelForm):
    class Meta:
       model = Blog    # используемая модель
       fields = ('title', 'description', 'content', 'image')    # заполняемые поля
       labels = {'title': 'Заголовок', 'description': 'Краткое содержание', 'content': 'Полное содержание', 'image': 'Картинка'}