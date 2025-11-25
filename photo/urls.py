from django.urls import path

#view.pyの中にあるすべてのクラスが対象
from . import views

app_name = 'photo'

urlpatterns = [
    #トップページを表示
    path('', views.IndexView.as_view(), name='index'),

    #投稿するためのビューを呼び出し
    path('post/', views.CreatePhotoView.as_view(), name='post'),

    #送信が完了したら表示するビューを呼び出し
    path('post_done/', views.PostSuccessView.as_view(), name='post_done'),
    
    # カテゴリ一覧ページ
    # photos/<Categorysテーブルのid値>にマッチング
    path(
        'photos/<int:category>',
        views.CategoryView.as_view(),
        name = 'photos_cat' 
    ),

    # ユーザーの投稿一覧ページ
    # photos/<ユーザーテーブルのid値>にマッチング
    path(
        'user-list/<int:user>',
        views.UserView.as_view(),
        name = 'user_list'
    ),
    
    # 詳細ページ
    # photo-detail/<Photo postsテーブルのid値>にマッチング
    path(
        'photo-detail/<int:pk>',
        views.DetailView.as_view(),
        name = 'photo_detail'
    ),

    path(
        'mypage/',
        views.MypageView.as_view(),
        name = 'mypage',
    ),
]