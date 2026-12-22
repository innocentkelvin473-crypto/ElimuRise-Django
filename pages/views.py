from django.shortcuts import render, redirect, get_object_or_404
from .models import Course
from .forms import ContactForm


def home(request):
    return render(request, 'pages/home.html')


def about(request):
    return render(request, 'pages/about.html')


def academy(request):
    query = request.GET.get('q', '').strip()
    courses = Course.objects.all()
    if query:
        courses = courses.filter(title__icontains=query)
    return render(request, 'pages/academy.html', {'courses': courses, 'query': query})


def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    return render(request, 'pages/course_detail.html', {'course': course})


def media(request):
    return render(request, 'pages/media.html')


def opportunities(request):
    return render(request, 'pages/opportunities.html')


def elimu_cares(request):
    return render(request, 'pages/elimu_cares.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'pages/contact.html', {'form': form})