from django.shortcuts import render


def index(request):
    """Landing page for Smith & Associates law firm."""
    return render(request, 'home/index.html')
