from django.http import Http404
from django.shortcuts import render, get_object_or_404

from blog.models import Category, Post

from . import constants


def index(request):
    template_name = 'blog/index.html'
    post_list = Post.objects.published(
    ).select_related(
        'category',
        'location',
        'author',
    )[:constants.POSTS_ON_INDEX]
    context = {
        'post_list': post_list
    }
    return render(request, template_name, context)


def post_detail(request, id):
    template_name = 'blog/detail.html'
    post = get_object_or_404(
        Post.objects.published(
        ).select_related(
            'category',
            'location',
            'author',
        ),
        id=id
    )
    context = {
        'post': post
    }

    if post is None:
        raise Http404('404')
    return render(request, template_name, context)


def category_posts(request, category_slug):
    template_name = 'blog/category.html'
    category = get_object_or_404(
        Category.objects.filter(is_published=True),
        slug=category_slug
    )
    post_list = Post.objects.published(
    ).select_related(
        'category',
        'location',
        'author',
    ).filter(category__slug=category_slug)
    context = {
        'category': category,
        'post_list': post_list,
    }
    return render(request, template_name, context)
