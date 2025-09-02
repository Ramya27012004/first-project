from django.shortcuts import render

# Create your views here.
def forms(request):
    return render(request,'forms.html')
def h(request):
    return render(request,'h.html')
def form1(request):
    return render(request,'form1.html')
def table(request):
    return render(request,'table.html')
