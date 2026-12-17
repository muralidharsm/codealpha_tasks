from django.test import TestCase
from .models import *


class Workflow(TestCase):
    def setUp(self):
        self.a = User.objects.create_user('first')
        self.b = User.objects.create_user('second')
        self.client.force_login(self.a)

    def test_membership(self):
        self.client.post('/',{'title':'Launch'})
        board = Project.objects.get()
        url = f'/board/{board.pk}/'
        self.assertEqual(self.client.post(url,dict(action='create',title='Plan',assignee=self.b.pk)).status_code,404)
        self.client.force_login(self.b)
        self.assertEqual(self.client.get(url).status_code,404)
        self.client.force_login(self.a)
        self.client.post(url,dict(action='invite',username=self.b.username))
        self.client.post(url,dict(action='create',title='Plan',assignee=self.b.pk))
        self.client.force_login(self.b)
        task = Task.objects.get()
        self.client.post(url,dict(action='move',task=task.pk,assignee=self.b.pk,stage='Done'))
        self.client.post(url,dict(action='note',task=task.pk,body='Ready'))
        self.assertEqual(Task.objects.get().status,'Done')
        self.assertContains(self.client.get(url),'Ready')
