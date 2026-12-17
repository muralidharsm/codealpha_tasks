from django.core.management.base import BaseCommand
from core.models import *


class Command(BaseCommand):
    help = 'Create sample content for local exploration'

    def handle(self, *args, **options):
        for art,(name,price,description) in enumerate([
            ('Dune Light',850,'A low sun above layered terracotta hills.'),
            ('Tidal Rhythm',1100,'Concentric waves in deep cobalt and ice blue.'),
            ('Afterglow',950,'A warm study of shape and negative space.'),
        ],1):
            Print.objects.get_or_create(name=name, defaults=dict(price=price,description=description,art=art))
