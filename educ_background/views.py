from django.shortcuts import render
from .forms import Input


def input_form(request):
  if request.method == 'POST':
    form = Input(request.POST)
    if form.is_valid():
      form.save()
      return render(request, 'educ_background/success.html')
  else:
    form = Input()
  return render(request, 'educ_background/modelform.html', {'form':form})

