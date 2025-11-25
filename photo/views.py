from django.shortcuts import render

from django.views.generic import TemplateView, ListView, DetailView

from django.views.generic import CreateView

from django.urls import reverse_lazy

from .forms import PhotoPostForm

from .models import PhotoPost

from django.utils.decorators import method_decorator

from django.contrib.auth.decorators import login_required

class IndexView(ListView):
  #使用するテンプレートの名前
  template_name = 'index.html'

  queryset = PhotoPost.objects.order_by('-posted_at')



# ログインインしないと表示されないビュー
# ログイン状態でなければsettings.pyのLOGIN_URLにリダイレクトされる
@method_decorator(login_required, name='dispatch')
class CreatePhotoView(CreateView):
    # forms.pyのPhotoPostFormをフォームクラスとして登録
    form_class = PhotoPostForm

    # レンダリングするテンプレート
    template_name = "post_photo.html"
    
    # フォームデータ登録完了後のリダイレクト先
    success_url = reverse_lazy('photo:post_done')

    #フォームが送信されたときに処理を実行
    def form_valid(self, form):
        '''CreateViewクラスのform_valid()をオーバーライド
        
        フォームのバリデーションを通過したときに呼ばれる
        フォームデータの登録をここで行う
        
        parameters:
          form(django.forms.Form):
            form_classに格納されているPhotoPostFormオブジェクト
        Return:
          HttpResponseRedirectオブジェクト:
            スーパークラスのform_valid()の戻り値を返すことで、
            success_urlで設定されているURLにリダイレクトさせる
        '''
        # commit=FalseにしてPOSTされたデータを取得
        # まだ保存していない
        postdata = form.save(commit=False)

        # ログインしているユーザー情報を取得
        # 誰が投稿したのかをデータに紐づけ
        postdata.user = self.request.user

        # 投稿データをデータベースに登録
        postdata.save()

        # 戻り値はスーパークラスのform_valid()の戻り値(HttpResponseRedirect)
        return super().form_valid(form)
    
class PostSuccessView(TemplateView):
  template_name = 'post_success.html'

class CategoryView(ListView):
  '''
  カテゴリページのビュー
  
  Attributes:
    template_name: レンダリングするテンプレート
    paginate_by: 1ページに表示するレコードの件数
  '''
  # index.htmlをレンダリングする
  template_name ='index.html'

  # 1ページに表示するレコードの件数
  paginate_by = 9

  def get_queryset(self):
      '''
      クエリを実行する
      
      self.kwargsの取得が必要なため、クラス変数querysetではなく、
      get_queryset（）のオーバーライドによりクエリを実行する
      
      Returns:
        クエリによって取得されたレコード
      '''     
      # self.kwargsでURLパラメータからカテゴリIDを取得
      # /category/3/ から
      # {'category': 3} 辞書で取得
      # self.kwargs['category'] でID:3を返す
      category_id = self.kwargs['category']

      # filter(フィールド名=id)で絞り込む
      categories = PhotoPost.objects.filter(category=category_id).order_by('-posted_at')

      # クエリによって取得されたレコードを返す
      return categories
  
class UserView(ListView):
  # index.htmlをレンダリングする
  template_name ='index.html'
  
  # 1ページに表示するレコードの件数
  paginate_by = 9

  def get_queryset(self):
    #ユーザーIDを取得
    user_id = self.kwargs['user']

    # filter(フィールド名=id)で絞り込む
    user_list = PhotoPost.objects.filter(user=user_id).order_by('-posted_at')

    # クエリによって取得されたレコードを返す
    return user_list
  
class DetailView(DetailView):
    '''
    詳細ページのビュー
    
    投稿記事の詳細を表示するのでDetailViewを継承する
     Attributes:
      template_name: レンダリングするテンプレート
      model: モデルのクラス
    '''
    # post.htmlをレンダリングする
    template_name ='detail.html'

    # クラス変数modelにモデルBlogPostを設定
    model = PhotoPost

class MypageView(ListView):
  template_name = 'mypage.html'
  paginate_by = 9

  def get_queryset(self):
    # self.request.user ログインしているユーザー
    queryset = PhotoPost.objects.filter(user=self.request.user).order_by('-posted_at')

    # クエリによって取得されたレコードを返す
    return queryset
  
