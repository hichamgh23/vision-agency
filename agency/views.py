from django.shortcuts import render
from .models import Solution

def index(request):
    # On récupère les solutions mises en avant et les autres
    featured_solutions = Solution.objects.filter(is_active=True, is_featured=True)
    all_solutions = Solution.objects.filter(is_active=True)
    
    context = {
        'featured': featured_solutions,
        'solutions': all_solutions,
    }
    return render(request, 'index.html', context)

def contact(request):
    return render(request, 'contact.html')