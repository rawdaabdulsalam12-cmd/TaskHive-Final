from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Task(models.Model):
    """
    A task/job that a client posts and wants a freelancer to complete.
    """

    # Choices for the 'status' field. Each tuple is (value_saved_in_db, label_shown_to_humans)
    STATUS_CHOICES = [
        ('Open', 'Open'),
        ('Assigned', 'Assigned'),
        ('Completed', 'Completed'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=100, help_text="e.g. Writing, Design, Coding")
    budget = models.DecimalField(max_digits=10, decimal_places=2)

    # ForeignKey = a many-to-one relationship: many tasks can belong to one User.
    # related_name='tasks' lets us write `user.tasks.all()` to get all tasks a user posted.
    # on_delete=CASCADE means: if the user account is deleted, delete their tasks too.
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')

    # auto_now_add=True: Django fills this in automatically the moment the row is created.
    created_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Open')

    # Once a bid is accepted, we store which bid won here (optional).
    winning_bid = models.OneToOneField(
        'Bid', on_delete=models.SET_NULL, null=True, blank=True, related_name='won_task'
    )

    # AI-generated risk assessment text (Part 5, "The AI Twist"). Optional/blank
    # because it is only filled in if the OpenAI call succeeds.
    ai_risk_assessment = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['-created_at']  # newest tasks first

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('task_detail', args=[self.pk])


class Bid(models.Model):
    """
    An offer made by a freelancer on a specific Task.
    """

    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='bids')
    freelancer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bids')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    message = models.TextField(help_text="Why are you the best person for this job?")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['amount']  # cheapest bid first, easy for the client to compare

    def __str__(self):
        return f"{self.freelancer.username} bid {self.amount} on {self.task.title}"
