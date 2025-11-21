from django.db import models
from django.conf import settings

class SnsPost(models.Model):

    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    # 本文用のフィールド
    content = models.TextField(
        verbose_name='本文'
        )
    # 投稿日時のフィールド
    posted_at = models.DateTimeField(
        verbose_name='投稿日時', # フィールドのタイトル
        auto_now_add=True       # 日時を自動追加
        )
    
    def __str__(self):
        '''Django管理サイトでデータを表示する際に識別名として
           投稿記事のタイトル(titleフィールドの値を表示するために必要
        
        Returns(str):投稿記事のタイトル
        '''
        return self.content
