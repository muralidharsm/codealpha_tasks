from django.core.management.base import BaseCommand
from core.models import *


class Command(BaseCommand):
    help = 'Create sample content for local exploration'

    def handle(self, *args, **options):
        for name,bio,body in [
            ('dev','Frontend developer','What’s your favourite way to make a form easier to use?'),
            ('maya','Designer and weekend photographer','Just finished a series of coastal prints. The hardest part was choosing only three colours.'),
        ]:
            user,created = User.objects.get_or_create(username=name)
            if created:
                user.set_unusable_password()
                user.save()
                Profile.objects.create(owner=user,bio=bio)
                Post.objects.create(author=user,body=body)
