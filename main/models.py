from django.db import models

class News(models.Model):
    title = models.CharField('Заголовок', max_length=200)
    content = models.TextField('Текст')
    date = models.DateTimeField('Дата', auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'


class Teacher(models.Model):
    name = models.CharField('Имя', max_length=100)
    position = models.CharField('Должность', max_length=200)
    bio = models.TextField('Биография')
    photo = models.ImageField('Фото', upload_to='teachers/', blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Преподаватель'
        verbose_name_plural = 'Преподаватели'


class Course(models.Model):
    LEVEL_CHOICES = [
        ('beginner', 'Начинающий'),
        ('middle', 'Средний'),
        ('advanced', 'Продвинутый'),
    ]

    name = models.CharField('Название', max_length=200)
    description = models.TextField('Описание')
    level = models.CharField('Уровень', max_length=20, choices=LEVEL_CHOICES, blank=True, null=True)
    duration = models.CharField('Длительность', max_length=100)
    price = models.IntegerField('Цена')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Курс'
        verbose_name_plural = 'Курсы'


class Enrollment(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    course = models.CharField(max_length=100)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.course}"


class Review(models.Model):
    name = models.CharField('Имя', max_length=100)
    text = models.TextField('Текст отзыва')
    date = models.DateTimeField('Дата', auto_now_add=True)
    is_published = models.BooleanField('Опубликовано', default=False)

    def __str__(self):
        return f"Отзыв от {self.name}"

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'


class Contact(models.Model):
    name = models.CharField('Имя', max_length=100)
    phone = models.CharField('Телефон', max_length=20)
    message = models.TextField('Сообщение')
    date = models.DateTimeField('Дата', auto_now_add=True)
    is_processed = models.BooleanField('Обработано', default=False)

    def __str__(self):
        return f"Сообщение от {self.name}"

    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'


class Story(models.Model):
    title = models.CharField('Заголовок', max_length=200)
    description = models.TextField('Описание')
    date = models.CharField('Дата', max_length=50)
    order = models.IntegerField('Порядок', default=0)
    is_active = models.BooleanField('Активна', default=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'История'
        verbose_name_plural = 'Истории'
        ordering = ['order']


class StoryPhoto(models.Model):
    story = models.ForeignKey(Story, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField('Фото', upload_to='stories/')
    order = models.IntegerField('Порядок', default=0)

    def __str__(self):
        return f'Фото для {self.story.title}'

    class Meta:
        verbose_name = 'Фото истории'
        verbose_name_plural = 'Фото историй'
        ordering = ['order']