from django.test import TestCase
from .models import *


class Workflow(TestCase):
    def setUp(self):
        self.a = User.objects.create_user('first')
        self.b = User.objects.create_user('second')
        self.client.force_login(self.a)

    def test_social(self):
        p = Post.objects.create(author=self.b,body='Example')
        for action,pk in [('follow',self.b.pk),('like',p.pk),('reply',p.pk)]:
            self.client.post('/write/',dict(action=action,id=pk,body='Nice'))
        self.assertContains(self.client.get('/?feed=following'),'Nice')
        self.assertEqual(p.likes.count(),1)
        self.client.post('/write/',dict(action='like',id=p.pk))
        self.assertEqual(p.likes.count(),0)
        self.client.logout()
        self.assertEqual(self.client.post('/write/',dict(action='post',body='x')).status_code,302)
        self.assertEqual(Post.objects.count(),1)
