from django.contrib import admin
from .models import Course, News, Teacher, Enrollment, Review, Contact, Story, StoryPhoto

admin.site.site_header = "Академгородок"
admin.site.site_title = "Управление сайтом"
admin.site.index_title = "Панель управления"


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'level', 'price', 'duration')
    list_filter = ('level',)
    search_fields = ('name',)


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'course', 'date')
    list_filter = ('course',)
    search_fields = ('name', 'phone')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'short_text', 'date', 'is_published')
    list_filter = ('is_published',)
    list_editable = ('is_published',)
    search_fields = ('name', 'text')

    def short_text(self, obj):
        return obj.text[:50] + '...' if len(obj.text) > 50 else obj.text

    short_text.short_description = 'Текст отзыва'


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'date')
    list_filter = ('date',)
    search_fields = ('name', 'phone', 'message')


@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)


@admin.register(StoryPhoto)
class StoryPhotoAdmin(admin.ModelAdmin):
    list_display = ('story', 'order')
    list_editable = ('order',)


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'date')
    search_fields = ('title',)


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'position')
    search_fields = ('name',)