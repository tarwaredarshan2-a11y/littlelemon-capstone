import datetime
import os

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand, CommandError

from restaurant.models import Booking, MenuItem


class Command(BaseCommand):
    help = "Seeds sample data and a local administrator account."

    def handle(self, *args, **options):
        admin_password = os.getenv("LITTLELEMON_ADMIN_PASSWORD")
        if not admin_password:
            raise CommandError(
                "Set LITTLELEMON_ADMIN_PASSWORD in the environment before seeding."
            )

        username = "admin"
        email = "admin@littlelemon.com"
        user, created = User.objects.get_or_create(
            username=username,
            defaults={"email": email},
        )
        if created:
            user.set_password(admin_password)
            user.is_superuser = True
            user.is_staff = True
            user.save()
            self.stdout.write(self.style.SUCCESS("Created local administrator account."))
        else:
            self.stdout.write(f"Administrator account '{username}' already exists.")

        menu_items = [
            {"title": "Greek Salad", "price": 12.99, "inventory": 25},
            {"title": "Bruschetta", "price": 7.99, "inventory": 40},
            {"title": "Lemon Dessert", "price": 8.50, "inventory": 15},
            {"title": "Grilled Fish", "price": 19.95, "inventory": 20},
            {"title": "Pasta Alfredo", "price": 14.50, "inventory": 30},
            {"title": "Mediterranean Pizza", "price": 16.00, "inventory": 18},
        ]

        for item_data in menu_items:
            item, was_created = MenuItem.objects.get_or_create(
                title=item_data["title"],
                defaults={
                    "price": item_data["price"],
                    "inventory": item_data["inventory"],
                },
            )
            if was_created:
                self.stdout.write(f"Added menu item: {item.title} (${item.price})")

        booking_data = {
            "name": "Sample Guest",
            "no_of_guests": 2,
            "booking_date": datetime.date.today() + datetime.timedelta(days=1),
            "booking_time": datetime.time(19, 0),
            "table_number": 1,
        }
        booking, booking_created = Booking.objects.get_or_create(
            name=booking_data["name"],
            booking_date=booking_data["booking_date"],
            booking_time=booking_data["booking_time"],
            defaults=booking_data,
        )
        if booking_created:
            self.stdout.write(
                self.style.SUCCESS(
                    f"Added sample reservation. Reference: {booking.booking_reference}"
                )
            )

        self.stdout.write(self.style.SUCCESS("Database seeding completed."))
