from django import forms
from .models import ModelForm

class Input(forms.ModelForm):
  class Meta:
    model = ModelForm
    fields = ['school_name', 'school_address', 'honors']


def clean(self):
  school_name = self.cleaned_data.get('school_name')
  if not school_name.startswith('Dalubhasaan', 'DLL'):
    raise forms.ValidationError('School Name not recognized')
  return school_name
