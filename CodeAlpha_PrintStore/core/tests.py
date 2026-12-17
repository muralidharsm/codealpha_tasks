from django.test import TestCase
from .models import *


class Workflow(TestCase):
    def setUp(self):
        self.a = User.objects.create_user('first')
        self.b = User.objects.create_user('second')
        self.client.force_login(self.a)

    def test_order(self):
        p = Print.objects.create(name='Echo',price=42,art=1)
        for _ in range(2):
            self.client.post(f'/change/{p.pk}/')
        self.client.post('/checkout/', {'total':1}, follow=True)
        p.price = 90
        p.save()
        self.assertEqual(Order.objects.get().total,84)
        self.assertEqual(Line.objects.get().price,42)
        self.client.post('/checkout/')
        self.assertEqual(Order.objects.count(),1)
        self.client.force_login(self.b)
        self.assertNotContains(self.client.get('/orders/'),'Echo')
