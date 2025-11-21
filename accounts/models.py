from django.db import models

from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):


    
# 👇 競合回避のため、groups フィールドを上書き
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name='グループ',
        blank=True,
        # 標準とは異なる一意の名前を設定
        related_name='customuser_set', 
        related_query_name='user',
    )
    
    # 👇 競合回避のため、user_permissions フィールドを上書き
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name='ユーザー権限',
        blank=True,
        # 標準とは異なる一意の名前を設定
        related_name='customuser_permissions',
        related_query_name='user',
    )


    def __str__(self):
        return self.username