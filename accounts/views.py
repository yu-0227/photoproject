from django.shortcuts import render

#CreateView = モデルのデータを作成
#フォームを入力することでデータできます
#TemplateView = テンプレートを読み込む
from django.views.generic import CreateView, TemplateView

#forms.py の CustomUserCreationForm クラスを読み込み
from .forms import CustomUserCreationForm

#フォームの送信が成功したときの
#リダイレクト先 = reverse_lazy
from django.urls import reverse_lazy

# サインアップページ
# ユーザーアカウントの登録
class SignUpView(CreateView):
    #ユーザー登録のフォームで使用するクラス
    form_class = CustomUserCreationForm

    #使用するテンプレート
    template_name = "signup.html"

    success_url = reverse_lazy('accounts:signup_success')

    #フォームが送信された時の処理
    def form_valid(self, form):
        # フォームに入力された値をデータベースに保存
        user = form.save()
        
        # これがないと上手くリダイレクトされないので必要
        self.object = user

        return super().form_valid(form)
    
class SignUpSuccessView(TemplateView):
  '''
  サインアップ成功ページのビュー
  '''

  # 使用するテンプレート
  template_name = "signup_success.html"