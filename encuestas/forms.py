from django import forms
from .models import Question,Choice

class EncuestaForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ('question_text',)
        labels = {'question_text':'Introduzca una frase'}

class RespuestaForm(forms.ModelForm):
    class Meta:
        model = Choice
        fields = ('choice_text',)
        labels = {'choice_text':'Introduzca una respuesta'}
