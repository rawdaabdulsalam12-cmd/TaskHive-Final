from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.views import LoginView, LogoutView

from .models import Task, Bid
from .forms import TaskForm, BidForm, RegisterForm
from .ai_utils import get_risk_assessment


# ---------------------------------------------------------------------------
# PART 4 - CRUD VIEWS
# ---------------------------------------------------------------------------

def home(request):
    """Homepage: lists every task whose status is still 'Open'."""
    open_tasks = Task.objects.filter(status='Open')
    return render(request, 'tasks/home.html', {'tasks': open_tasks})


@login_required
def post_task(request):
    """Lets a logged-in user create a new task."""
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            # commit=False: build the Task object in memory first, without
            # saving to the DB yet, so we can set created_by ourselves.
            task = form.save(commit=False)
            task.created_by = request.user

            # Part 5 - "The AI Twist": ask the AI for a risk assessment
            # the moment the task is created, and store it on the task.
            task.ai_risk_assessment = get_risk_assessment(task.title, task.description)

            task.save()
            messages.success(request, "Your task was posted successfully!")
            return redirect('task_detail', pk=task.pk)
    else:
        form = TaskForm()

    return render(request, 'tasks/post_task.html', {'form': form})


def task_detail(request, pk):
    """Shows one task's full details plus its list of bids (visible to all)."""
    task = get_object_or_404(Task, pk=pk)
    user_already_bid = False
    if request.user.is_authenticated:
        user_already_bid = task.bids.filter(freelancer=request.user).exists()

    return render(request, 'tasks/task_detail.html', {
        'task': task,
        'user_already_bid': user_already_bid,
    })


@login_required
def place_bid(request, pk):
    """Lets a logged-in freelancer place a bid on a specific task."""
    task = get_object_or_404(Task, pk=pk)

    # Basic guard rails: the poster shouldn't bid on their own task,
    # and closed tasks shouldn't receive new bids.
    if task.created_by == request.user:
        messages.error(request, "You can't bid on your own task.")
        return redirect('task_detail', pk=task.pk)

    if task.status != 'Open':
        messages.error(request, "This task is no longer open for bids.")
        return redirect('task_detail', pk=task.pk)

    if request.method == 'POST':
        form = BidForm(request.POST)
        if form.is_valid():
            bid = form.save(commit=False)
            bid.task = task
            bid.freelancer = request.user
            bid.save()
            messages.success(request, "Your bid was placed successfully!")
            return redirect('task_detail', pk=task.pk)
    else:
        form = BidForm()

    return render(request, 'tasks/bid_form.html', {'form': form, 'task': task})


@login_required
def task_bids(request, pk):
    """
    Lets the task's OWNER see every bid placed on it, and choose a winner.
    Choosing a winner sets the task's status to 'Assigned'.
    """
    task = get_object_or_404(Task, pk=pk)

    if task.created_by != request.user:
        messages.error(request, "Only the task owner can view and choose bids.")
        return redirect('task_detail', pk=task.pk)

    if request.method == 'POST':
        bid_id = request.POST.get('bid_id')
        winning_bid = get_object_or_404(Bid, pk=bid_id, task=task)
        task.winning_bid = winning_bid
        task.status = 'Assigned'
        task.save()
        messages.success(request, f"{winning_bid.freelancer.username} was chosen for this task!")
        return redirect('task_detail', pk=task.pk)

    bids = task.bids.all()
    return render(request, 'tasks/task_bids.html', {'task': task, 'bids': bids})


# ---------------------------------------------------------------------------
# PART 2 - AUTHENTICATION VIEWS
# ---------------------------------------------------------------------------

class TaskHiveLoginView(LoginView):
    template_name = 'registration/login.html'


class TaskHiveLogoutView(LogoutView):
    next_page = 'home'


def register(request):
    """Lets a brand-new user create an account."""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # log them in immediately after registering
            messages.success(request, f"Welcome to TaskHive, {user.username}!")
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'registration/register.html', {'form': form})
