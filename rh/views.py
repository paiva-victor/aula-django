from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')
def produtos(resquest):
    return render(resquest,'produtos.html')
def clientes(resquest):
    return render(resquest,'clientes.html')

