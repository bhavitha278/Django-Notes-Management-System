from django.shortcuts import render,redirect,get_object_or_404
from .models import question
from django.contrib.auth.models import User
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import permission_required
from django.views.decorators.http import require_POST
@login_required
def home(request):
    return render(request, 'notes/home.html')


@login_required
def subject(request, subject):

    if request.method == 'POST':
        question_text = request.POST.get('question')
        answer_text = request.POST.get('answer')

        if question_text and answer_text:
            question.objects.create(
                subject=subject,
                question=question_text,
                answer=answer_text
            )

        return redirect('/notes/' + subject + '/')

    questions = question.objects.filter(subject=subject)

    selected_id = request.GET.get('id')

    if selected_id:
        selected = questions.filter(id=selected_id).first()
    else:
        selected = questions.first()

    return render(request, 'notes/question.html', {
        'questions': questions,
        'selected': selected,
        'subject': subject
    })


@login_required
@permission_required('notes.change_question')
def update(request, id):
    obj = get_object_or_404(question, id=id)

    if request.method == 'POST':
        obj.question = request.POST.get('question')
        obj.answer = request.POST.get('answer')
        obj.save()

        return redirect('/notes/' + obj.subject + '/?id=' + str(obj.id))

    return render(request, 'notes/update.html', {'obj': obj})

@login_required
def delete(request, id):
    obj = get_object_or_404(question, id=id)
    subject_name = obj.subject

    if request.method == 'POST':
        obj.delete()

    return redirect('/notes/' + subject_name + '/')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
           
            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, 'notes/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'notes/login.html', {'form': form})
@require_POST
def user_logout(request):
    logout(request)
    return redirect('login')
