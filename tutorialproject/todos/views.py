from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import PersonForm, TodoForm
from .models import Person, Todo
# Create your views here.

def hello_world(request):
    return HttpResponse("Hello, World!")

def hello_python(request):
    return HttpResponse("Hello, Python!")

def hello_html_view(request):
    return render(request, 'todos/hello.html')

def hello_path(request, num1, num2):
    return HttpResponse(f"Hello, {num1 + num2}!")

def hello_query(request):
    return HttpResponse(f"Your query was {request.GET.get('q')}")

def special_view(request):
    return redirect('hello_query')

def post_example(request):
    if request.method == 'POST':
        form = PersonForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            age = form.cleaned_data['age']
            job = form.cleaned_data['job']
            return HttpResponse(f"Received: Name - {name}, Age - {age}, Job - {job}")
    else:
        form = PersonForm()
    return render(request, 'todos/submit.html', {'form': form})

def template_example(request):
    context = {
        'name': 'Alice',
        'age': 30,
        'skills': ['Python', 'Django', 'JavaScript', 'HTML']
    }
    return render(request, 'todos/template_demo.html', context)
def base_example(request):
    return render(request, 'todos/base.html')

def todos_view(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            todo = form.save()
            return HttpResponse(f"Todo '{todo.title}' created successfully!")
    else:
        form = TodoForm()
        todos = Todo.objects.all()
        return render(request, 'todos/todos.html', {'form': form, 'todos': todos})

def person_detail(request, person_id):
    person = Person.objects.filter(id=person_id).first()
    todos = person.todos.all()
    return render(request, 'todos/person_detail.html', {'person': person, 'todos': todos})

def delete_todo(request, todo_id):
    todo = Todo.objects.filter(id=todo_id).first()
    todo.delete()
    return redirect('todos_view')

def toggle_todo(request, todo_id):
    todo = Todo.objects.filter(id=todo_id).first()
    todo.completed = not todo.completed
    todo.save()
    return redirect('todos_view')
#def post_example(request):
#     if request.method == 'POST':
#         data = request.POST.get('data_field')
#         return HttpResponse(f"You posted: {data}")
#     return render(request, 'todos/post_form.html')