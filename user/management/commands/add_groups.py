from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group


class Command(BaseCommand):
    help = "Seed default user groups"

    def handle(self, *args, **kwargs):
        Group.objects.get_or_create(name="Admin")
        Group.objects.get_or_create(name="Member")
        self.stdout.write(self.style.SUCCESS("Groups seeded successfully"))
