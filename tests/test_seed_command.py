import os
from io import StringIO
from unittest.mock import patch

from django.contrib.auth.models import User
from django.core.management import call_command, CommandError
from django.test import TestCase


class SeedCommandTests(TestCase):
    def test_seed_requires_admin_password(self):
        with patch.dict(os.environ, {"LITTLELEMON_ADMIN_PASSWORD": ""}):
            with self.assertRaises(CommandError):
                call_command("seed_littlelemon")

        self.assertFalse(User.objects.filter(username="admin").exists())

    def test_seed_uses_configured_password_without_printing_it(self):
        password = "test-only-password"
        output = StringIO()
        with patch.dict(os.environ, {"LITTLELEMON_ADMIN_PASSWORD": password}):
            call_command("seed_littlelemon", stdout=output)

        admin = User.objects.get(username="admin")
        self.assertTrue(admin.is_superuser)
        self.assertTrue(admin.check_password(password))
        self.assertNotIn(password, output.getvalue())
