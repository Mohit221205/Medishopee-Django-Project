# store/views.py
from django.shortcuts import render
from .models import Medicine, Category

def storefront(request):
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    
    medicines = Medicine.objects.all()
    
    # Process Category Filter Button Clicks
    if category_id:
        medicines = medicines.filter(category_id=category_id)
        
    # Process Text Query Keywords
    if query:
        medicines = medicines.filter(name__icontains=query) | medicines.filter(generic_name__icontains=query)
        
    categories = Category.objects.all()
    
    context = {
        'medicines': medicines,
        'categories': categories,
        'query': query,
        'current_category': category_id,
    }
    return render(request, 'store/storefront.html', context)