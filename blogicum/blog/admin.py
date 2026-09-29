from django.contrib import admin

from .models import Category, Location, Post


class PostInline(admin.TabularInline):
    model = Post
    extra = 1


class CategoryAdmin(admin.ModelAdmin):
    inlines = (PostInline,)


class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'is_published',
        'author',
        'location',
        'pub_date',
    )
    list_editable = (
        'is_published',
    )
    list_filter = (
        'category',
        'author',
        'pub_date',
    )
    search_fields = (
        'title',
        'author__username',
        'location__name',
        'category__title',
    )


admin.site.register(Category, CategoryAdmin)
admin.site.register(Location)
admin.site.register(Post, PostAdmin)
