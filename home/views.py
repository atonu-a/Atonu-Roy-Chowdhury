from django.shortcuts import render
from .models import *
from django.db.models import Case, When, Value, IntegerField

def home(request):    
    skills =  Skills.objects.all().order_by('id')
    projects =  Projects.objects.select_related(
        'category',
    ).prefetch_related(
        'skills'    
    ).order_by(
        Case(
            When(priority='high', then=Value(1)),
            When(priority='medium', then=Value(2)),
            When(priority='low', then=Value(3)),
            output_field=IntegerField()
        ) ,
        '-id'   
    )[:3]
    data = {
        "skills":skills,
        "projects":projects,
    }
    
    return render(request,"base.html", data)

def projects(request):
    
    category = Category.objects.all().order_by('id')
    projects =  Projects.objects.select_related(
        'category',
    ).prefetch_related(
        'skills'
    ).order_by('-id')
    skills = Skills.objects.all().order_by("-id")
    data = {
        "category": category,
        "projects":projects,
        "skills":skills,
    }
    return render(request, "projects.html", data)



    
