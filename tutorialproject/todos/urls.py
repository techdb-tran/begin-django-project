from django.urls import path

from . import views
urlpatterns = [
    path('hello/', views.hello_world, name='hello_world'),
    path('', views.hello_python, name='hello_python'),
    path('htmlrender', views.hello_html_view, name='hello_html'),
    path('special', views.special_view, name='special_view'),
    path('helloquery', views.hello_query, name='hello_query'),
    path('hello/<int:num1>/<int:num2>', views.hello_path, name='hello_path'),
    path('postexample', views.post_example, name='post_example'),
    path('submit', views.post_example, name='form_example'),
    path('base', views.base_example, name='base_example'),
    path('todos', views.todos_view, name='todos_view'),
    path('person/<int:person_id>', views.person_detail, name='person_detail'),
    path('delete_todo/<int:todo_id>', views.delete_todo, name='delete_todo'),
    path('toggle_todo/<int:todo_id>', views.toggle_todo, name='toggle_todo'),
    path('templateexample', views.template_example, name='template_example'),
]