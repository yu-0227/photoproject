from django.db import models

#accountsフォルダーの中にあるmodels.py
#に書かれているCustomUserクラスを読み込み
from accounts.models import CustomUser

class Category(models.Model):
    #CharField = 文字列
    #最大文字数の制限 = max_length
    title = models.CharField(
        verbose_name = 'カテゴリ',
        max_length=20
    )

    def __str__(self):
        return self.title
    

class PhotoPost(models.Model):
    #ForeignKey = 外部キー
    user = models.ForeignKey(
        #関連させる場所
        CustomUser,
        
        verbose_name = 'ユーザー',
        
        #削除範囲
        on_delete = models.CASCADE
    )

    category = models.ForeignKey(
        #関連させる場所
        Category,

        verbose_name = 'カテゴリ',

        #削除範囲
        on_delete = models.PROTECT
    )

    title = models.CharField(
        verbose_name = 'タイトル',
        max_length = 200
    )

    content = models.TextField(
        verbose_name = 'コメント'
    )

    image1 = models.ImageField(
        verbose_name = 'イメージ1',
        upload_to = 'photos'
    )

    image2 = models.ImageField(
        verbose_name = 'イメージ2',
        upload_to = 'photos',

        #必須項目かどうかの設定
        #Trueなら必須項目ではない
        blank=True,
        null=True
    )

    #DateTimeField = 日時のフィールド
    posted_at = models.DateTimeField(
        verbose_name = '投稿日時',

        #投稿したときに日時が自動で割り当てられる
        auto_now_add=True
    )

    def __str__(self):
        return self.title