#フォームを作るための読み込み
from django.forms import ModelForm

#modelos.pyの中にPhotoPostクラス
from .models import PhotoPost

class PhotoPostForm(ModelForm):
    class Meta:
        model = PhotoPost
        fields = ['category', 'title', 'content', 'image1', 'image2']