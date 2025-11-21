from django.shortcuts import render
# django.views.genericからTemplateView、ListViewをインポート
from django.views.generic import TemplateView, ListView, CreateView
# django.views.genericからCreateViewをインポート
from .models import SnsPost
from .forms import PostForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

class IndexView(ListView):
    '''トップページのビュー
    '''
    # index.htmlをレンダリングする
    template_name ='index.html'

    context_object_name = 'orderby_records'

    queryset = SnsPost.objects.order_by('-posted_at')


class PostCreateView(LoginRequiredMixin, CreateView):
    model = SnsPost
    form_class = PostForm
    template_name = 'post_form.html'

    success_url = reverse_lazy('snsapp:index')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    

