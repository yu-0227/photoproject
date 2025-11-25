from django.db import models

# AbstractUserクラスをインポート
# AbstractUser ユーザーを管理する機能がある
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    '''
    Userモデルを継承したカスタムユーザーモデル
    これから設定するので一旦はpass文で
    '''
    pass

