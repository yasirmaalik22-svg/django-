from django.db import models

# Create your models here.


class Article(models.Model):
    author = models.ForeignKey("auth.User",on_delete=models.CASCADE,verbose_name= "Yazar")
    title = models.CharField(max_length=78,verbose_name= "Başlık")
    content = models.TextField(verbose_name="İçerik")
    created_date = models.DateTimeField(auto_now_add=True,verbose_name="Oluşturulma tarihi")
    article_image = models.FileField(blank=True,null=True,verbose_name="makaleye fotoğraf ekleyebilirsiniz")
    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_date']




class Comment(models.Model):
    article = models.ForeignKey(Article,on_delete=models.CASCADE,verbose_name="Makale",related_name="Comments")
    comment_author = models.CharField(max_length=20,verbose_name="isim")
    comment_content = models.CharField(max_length=150,verbose_name="yorum")
    comment_date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.comment_author
    
    class Meta:
        ordering = ['-comment_date']