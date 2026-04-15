from django.shortcuts import render, redirect
from .models import Course, News, Teacher, Enrollment, Review, Contact, Story, StoryPhoto


def index(request):
    courses = Course.objects.all()[:4]
    news = News.objects.all()[:3]
    stories = Story.objects.filter(is_active=True).order_by('order')
    stories_data = []
    for story in stories:
        photos = story.photos.all().order_by('order')
        stories_data.append({
            'id': story.id,
            'title': story.title,
            'description': story.description,
            'date': story.date,
            'photos': [photo.image.url for photo in photos]
        })
    return render(request, 'main/index.html', {
        'courses': courses,
        'news': news,
        'stories': stories,
        'stories_data': stories_data
    })


def courses_page(request):
    courses = Course.objects.all()
    return render(request, 'main/courses.html', {'courses': courses})


def teachers_page(request):
    teachers = Teacher.objects.all()
    return render(request, 'main/teachers.html', {'teachers': teachers})


def reviews_page(request):
    reviews = Review.objects.filter(is_published=True)
    return render(request, 'main/reviews.html', {'reviews': reviews})


def contacts_page(request):
    return render(request, 'main/contacts.html')


def enroll(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email', '')
        course = request.POST.get('course')

        print(f"=== СОХРАНЕНИЕ ЗАЯВКИ ===")
        print(f"Имя: {name}")
        print(f"Телефон: {phone}")
        print(f"Курс: {course}")

        if name and phone and course:
            Enrollment.objects.create(
                name=name,
                phone=phone,
                email=email,
                course=course
            )
            print("✅ Заявка сохранена!")
        else:
            print("❌ Ошибка: не все поля заполнены")

    # Возвращаемся на страницу курсов
    return redirect('/courses/')


def add_review(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        text = request.POST.get('text')
        if name and text:
            Review.objects.create(name=name, text=text, is_published=False)
    return redirect('/reviews/')


def send_message(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        if name and phone and message:
            Contact.objects.create(name=name, phone=phone, message=message)
    return redirect('/contacts/')