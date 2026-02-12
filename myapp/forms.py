from django import forms
from .models import Project

class CreateNewTask(forms.Form):
    title = forms.CharField(label="Titulo de tarea", max_length=200, widget=forms.TextInput(attrs={'class': 'input'}))
    description = forms.CharField(label="Descripcion de la tarea", widget=forms.Textarea(attrs={'class': 'input'}))
    # No olvides agregar el campo project para evitar el error anterior
    project = forms.ModelChoiceField(queryset=Project.objects.all(), label="Proyecto")

class CreateNewProject(forms.Form): # <--- REVISA QUE ESTÉ ESCRITO ASÍ
    name = forms.CharField(label="Nombre del Proyecto", max_length=200, widget=forms.TextInput(attrs={'class': 'input'}))