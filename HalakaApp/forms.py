from django import forms
from django.forms import ModelForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.forms import UserCreationForm
from .models import Students ,Degree



class StudentsForm(forms.ModelForm):

    class Meta:
        model = Students
        fields = ('ikama_number' , 'firstname', 'other_name', 'surname', 'center_id', 'sex', 'course_id')


class DegreeForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(DegreeForm, self).__init__(*args, **kwargs)
        self.fields['stud_id'].widget.attrs['readonly'] = True
    class Meta:
        model = Degree
        fields = "__all__"






