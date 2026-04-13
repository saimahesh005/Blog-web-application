from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.urls import reverse
from .models import Post, Aboutus
from django.http import Http404
from django.core.paginator import Paginator
from .forms import ContactForm
import logging
# Create your views here.
# static demo data for posts
# posts = [
#         {'id': 1, 'title': ' Post 1', 'content': 'content of post 1'},
#         {'id': 2, 'title': ' Post 2', 'content': 'content of post 2'},
#         {'id': 3, 'title': ' Post 3', 'content': 'content of post 3'},
#         {'id': 4, 'title': ' Post 4', 'content': 'content of post 4'},
#     ]


def index(request):
    blog_title = "Latest Posts"
# gettind data fron post in models.py
    all_posts = Post.objects.all()  #posts to all_posts
# paginator
    paginator = Paginator(all_posts, 5)  # Show 5 posts per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request,'blog/index.html', {'blog_title': blog_title, 'page_obj': page_obj})


def detail(request, slug):
    # static data
    # post = next((item for item in posts if item["id"] == post_id), None)
    try:
    # getting data from post in models.py by post_id
        post = Post.objects.get(slug =slug)
        related_posts = Post.objects.filter(category=post.category).exclude(id=post.id)
    except Post.DoesNotExist:
        raise Http404("Post not found")
        # return redirect("blog:index")
        # return HttpResponse("Post not found", status=404)
    return render(request,'blog/detail.html', {'post': post, 'related_posts': related_posts})

def old_url_redirect(request):
    return redirect(reverse("blog:new_page_url"))

def new_url_view(request): 
    return render(request, 'blog/new_page.html')

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        name=request.POST.get('name')
        email=request.POST.get('email') 
        message=request.POST.get('message')
        logger = logging.getLogger("TESTING")
        if form.is_valid():            
            logger.debug(
                f'POST data is {form.cleaned_data["name"]} '
                  f'{form.cleaned_data["email"]} '
                  f'{form.cleaned_data["message"]}'
            )
            # send email or save to database
            success_message = "Thank you for contacting us! We will get back to you soon."
            return render(request,'blog/contact.html', { 'success_message': success_message})
        else:
            # log the form errors for debugging
            logger.debug('Form is not valid')
        return render(request,'blog/contact.html', {'form': form, 'name': name, 'email': email, 'message': message})

    return render(request, 'blog/contact.html')


def about(request):
    about_content = Aboutus.objects.first()
    if about_content is None or not about_content.content :
        about_content = "About us content is not available at the moment."
    else:
        about_content = about_content.content   
    return render(request, 'blog/about.html', {'about_content': about_content})