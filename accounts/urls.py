from django.urls import path

#views.pyのクラスをすべて読み込む
from . import views

#django.contrib.auth
#ユーザー認証(ログイン、ログアウト)を扱うための標準的なビュー
#as auth_veiws 名前被りの防止
from django.contrib.auth import views as auth_veiws

app_name = 'accounts'

urlpatterns = [
    # 1つ目が signup にマッチしたパターン
    # ユーザーを登録するページ
    path(
        'signup/',
        views.SignUpView.as_view(),
        name = 'signup'
    ),
    
    # 2つ目が signup_success にマッチしたパターン
    # ユーザーの登録が完了したページ
    path(
        'signup_success/',
        views.SignUpSuccessView.as_view(),
        name='signup_success'
    ),

    #ログインページ
    path(
        'login/',
        #LoginView = ログインで使うのビュー
        #LoginViewのときはas_viewで中でtemplate_nameの指定が必要
        auth_veiws.LoginView.as_view(template_name = 'login.html'),
        name = 'login'
    ),

    #ログアウトページ
    path(
        'logout/',
        #LogoutView = ログアウトで使うのビュー
        #LogoutViewのときもas_viewで中でtemplate_nameの指定が必要
        auth_veiws.LogoutView.as_view(template_name = 'logout.html'),
        name = 'logout'
    ),
]