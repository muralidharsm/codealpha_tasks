from django.core.management.base import BaseCommand
from core.models import *


class Command(BaseCommand):
    help = 'Create sample content for local exploration'

    def handle(self, *args, **options):
        self.stdout.write('Register two accounts and add a teammate by username.')
