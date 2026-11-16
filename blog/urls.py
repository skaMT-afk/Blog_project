from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('',
         views.post_list,
         name='post_list'),
    path('search/',
         views.post_search,
         name='post_search'),
    path('tag/<slug:tag_slug>/',
         views.post_list,
         name='post_list_by_tag'),
    path('<int:year>/<int:month>/<int:day>/<slug:slug>/',
         views.post_detail,
         name='post_detail'),
    path('<int:post_id>/share/',
         views.post_share,
         name='post_share'),
    path('<int:post_id>/comment/',
         views.post_comment,
         name='post_comment'),
    path('create/', views.post_create, name='post_create'),
]