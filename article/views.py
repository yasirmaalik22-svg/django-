from django.shortcuts import render,HttpResponse,redirect,get_object_or_404
from .forms import ArticleForm
from django.contrib import messages
from.models import Article,Comment
from django.contrib.auth.decorators import login_required
# Create your views here.



def articles(request):
    query = request.GET.get("q")

    if query:
        articles = Article.objects.filter(title__contains=query)
        return render (request,"articles.html",{"articles":articles})

    articles = Article.objects.all()

    return render (request,"articles.html",{"articles":articles})



def index(request):
    context = {
    "numbers":[1,2,3,4,5,6]
    }
    return render(request,"index.html",context)



def about(request):
    return render(request,"about.html")




@login_required(login_url = "user:login")
def dashboard(request):
    articles = Article.objects.filter(author = request.user)
    context = {

        "articles":articles
    }

    return render(request,"dashboard.html",context)



@login_required(login_url = "user:login")
def addArticle(request):
    form = ArticleForm(request.POST or None,request.FILES or None)
    if form.is_valid():
        article = form.save(commit= False)
        article.author = request.user
        article.save()
        
        messages.success(request,"makale başarılı bir şekilde eklendi")
        return redirect("article:dashboard")
     

     
    return render(request,"addarticle.html",{"form":form})



def detail(request, id):
    article = get_object_or_404(Article, id=id)

    comments = Comment.objects.filter(
        article=article
    ).order_by("-comment_date")

    return render(request, "detail.html", {
        "article": article,
        "comments": comments
    })



@login_required(login_url = "user:login")
def updateArticle(request,id):
    article = get_object_or_404(Article,id = id)
    form = ArticleForm(request.POST or None,request.FILES or None,instance= article)
    if form.is_valid():
        article = form.save(commit= False)
        article.author = request.user
        article.save()
        
        messages.success(request,"makale başarılı bir şekilde güncellendi")
        return redirect("article:dashboard")
     
    return render(request,"update.html",{"form":form})



@login_required(login_url = "user:login")
def deleteArticle(request,id):
    article = get_object_or_404(Article,id = id)
    article.delete()

    messages.success(request,"Makale Başarı ile silindi")
    return redirect("article:dashboard")



@login_required(login_url="user:login")
def addComment(request, id):
    article = get_object_or_404(Article, id=id)

    if request.method == "POST":
        content = request.POST.get("comment")

        if content:
            Comment.objects.create(
                article=article,
                comment_content=content,
                comment_author=request.user
            )

    return redirect("article:detail", id=id)