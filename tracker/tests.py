from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Budget, Category, Expense


class SignupTests(TestCase):
    def test_visitor_can_sign_up_and_reach_dashboard(self):
        response = self.client.post(reverse('signup'), {
            'username': 'visitor',
            'password1': 'a-long-test-pass-91',
            'password2': 'a-long-test-pass-91',
        }, follow=True)
        self.assertContains(response, 'Welcome, visitor!')

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse('dashboard'))
        self.assertRedirects(response, '/accounts/login/?next=/')


class BudgetTests(TestCase):
    def test_budget_counts_only_current_month(self):
        user = User.objects.create_user('student', password='a-long-test-pass-91')
        food = Category.objects.create(user=user, name='Food')
        Budget.objects.create(user=user, category=food, monthly_limit=100)
        today = timezone.localdate()
        last_month = today.replace(day=1) - timedelta(days=1)
        for date, amount in ((today, 30), (last_month, 500)):
            Expense.objects.create(user=user, category=food, amount=amount,
                                   description='x', date=date)
        self.client.force_login(user)
        item = self.client.get(reverse('dashboard')).context['budget_progress'][0]
        self.assertEqual(item['spent'], 30)
        self.assertFalse(item['is_over'])
