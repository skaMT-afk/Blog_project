from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse


class AccountTests(TestCase):
    def test_signup_creates_a_profile(self):
        response = self.client.post(reverse('signup'), {
            'username': 'reader',
            'first_name': 'Demo',
            'last_name': 'Reader',
            'email': 'reader@example.com',
            'password1': 'test-only-safe-pass--819',
            'password2': 'test-only-safe-pass--819',
        })
        self.assertRedirects(response, reverse('login'))
        user = get_user_model().objects.get(username='reader')
        self.assertEqual(user.profile.user, user)
        self.client.force_login(user)
        self.assertContains(self.client.get(reverse('users-profile')), 'accounts/default.jpg')

    @override_settings(MAILERS={'default': {'BACKEND': 'django.core.mail.backends.locmem.EmailBackend'}})
    def test_password_reset_builds_a_confirmation_link(self):
        user = get_user_model().objects.create_user(
            username='reader', email='reader@example.com', password='test-only-safe-pass--819',
        )
        response = self.client.post(reverse('password_reset'), {'email': user.email})
        self.assertRedirects(response, reverse('password_reset_done'))
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('/accounts/reset/', mail.outbox[0].body)
