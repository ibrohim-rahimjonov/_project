from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView

from configapp.models import News, Category
from .forms import *

# Create your views here.

def index(request):
    news = News.objects.all()
    cats = Category.objects.all()
    context = {
        'news' : news,
        'cats' : cats,
        'title': 'New Project'
    }
    return render(request,'index.html',context)

def add_category(request):
    if request.method =='POST':
        form = CategoryForm(data=request.POST)
        if form.is_valid():
            form.save()
        return redirect('home')

    else:
        form = CategoryForm()
    return render(request,'add_category.html',{'form':form})

def add_news(request):
    if request.method == 'POST':
        form = NewsForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = NewsForm()
    return render(request,'add_news.html',{'form': form})

def category(request,pk):
    news = News.objects.filter(category=pk)
    cats = Category.objects.all()
    context={
        'news': news,
        'cats': cats,
        'title': 'Category'
    }
    return render(request,'category.html',context)


class HomeNews(ListView):
    model = News
    template_name = 'index.html'
    context_object_name = 'news'
    extra_context = {'title': 'Main Page',
                     'category': Category.objects.all() }


    def get_context_data(self, *, object_list =None, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = "Main Title"
        context['category']= Category.objects.all()
        return context

    def get_queryset(self):
        return News.objects.filter(is_bool=True)


class NewsByCategory(ListView):
    model = News
    template_name = 'category.html'
    context_object_name = 'news'
    allow_empty = False

    def get_context_data(self, *, object_list = ..., **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = Category.objects.all()
        return context

    def get_queryset(self):
        return News.objects.filter(category=self.kwargs['pk'])


class ViewNews(DetailView):
    model = News
    context_object_name = 'news'
    template_name = 'index.html'
    pk_url_kwarg = 'pk'





