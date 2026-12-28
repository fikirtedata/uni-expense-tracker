from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .models import Expense, Category, Budget

class TrackerTests(TestCase):
    def test_dashboard_requires_login(self):
        response = self.client.get(reverse('dashboard'))     # visit without logging in
        self.assertRedirects(response, '/accounts/login/?next=/')

    def test_cannot_delete_another_users_expense(self):
        owner = User.objects.create_user('owner', password='test-pass-91x')
        other = User.objects.create_user('other', password='test-pass-91x')
        expense = Expense.objects.create(
            user=owner, amount=50, description='lunch', date=timezone.localdate())

        self.client.force_login(other)                       # log in as the wrong person
        response = self.client.post(reverse('delete_expense', args=[expense.pk]))

        self.assertEqual(response.status_code, 404)          # refused
        self.assertTrue(Expense.objects.filter(pk=expense.pk).exists())  # still there

    def test_visitor_can_sign_up(self):
        response = self.client.post(reverse('signup'), {
            'username': 'visitor',
            'password1': 'a-long-test-pass-91',
            'password2': 'a-long-test-pass-91',
        }, follow=True)                                      # follow the redirect
        self.assertContains(response, 'Welcome, visitor!')

    def test_budget_counts_only_current_month(self):
        user = User.objects.create_user('student', password='test-pass-91x')
        food = Category.objects.create(user=user, name='Food')
        Budget.objects.create(user=user, category=food, monthly_limit=100)
        today = timezone.localdate()
        last_month = today.replace(day=1) - timedelta(days=1)
        Expense.objects.create(user=user, category=food, amount=30, description='x', date=today)
        Expense.objects.create(user=user, category=food, amount=500, description='x', date=last_month)

        self.client.force_login(user)
        item = self.client.get(reverse('dashboard')).context['budget_progress'][0]

        self.assertEqual(item['spent'], 30)                  # last month is ignored
        self.assertFalse(item['is_over'])

    def test_over_budget_is_flagged(self):
        user = User.objects.create_user('student', password='test-pass-91x')
        food = Category.objects.create(user=user, name='Food')
        Budget.objects.create(user=user, category=food, monthly_limit=20)
        Expense.objects.create(
            user=user, category=food, amount=30, description='x', date=timezone.localdate())

        self.client.force_login(user)
        item = self.client.get(reverse('dashboard')).context['budget_progress'][0]

        self.assertTrue(item['is_over'])                     