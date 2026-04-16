from django.shortcuts import render

def home(request):
    # Requirement: 3 variables with different types
    ctx = {
        'site_title': "Najme's Dev Studio", # String
        'is_active': True,           # Boolean
        'page_id': 101               # Integer
    }
    return render(request, 'static_pages_templates/home.html', ctx)

def about(request):
    # Requirement: List of mixed types (length 6)
    ctx = {
        'mixed_list': ["Django", 3.14, 2026, "DaisyUI", False, "Template-Master"]
    }
    return render(request, 'static_pages_templates/about.html', ctx)

def services(request):
    # Requirement: Dictionary with 5 elements
    ctx = {
        'services_dict': {
            'Web_Design': 'Professional',
            'Cloud_Hosting': 'Available',
            'Support_Hours': 24,
            'Security': 'SSL Plus',
            'Update_Status': 'Latest'
        }
    }
    return render(request, 'static_pages_templates/services.html', ctx)

def contact(request):
    return render(request, 'static_pages_templates/contact.html')