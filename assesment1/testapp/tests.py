from django.test import TestCase

from rest_framework.test import APITestCase


class DatasetTest(APITestCase):

    def test_create_dataset(self):
        response = self.client.post('/api/datasets/', {
            "name": "Customer"
        })
        self.assertEqual(response.status_code, 201)

    def test_duplicate_element_not_allowed(self):
        dataset = self.client.post('/api/datasets/', {
            "name": "Customer"
        }).data

        self.client.post('/api/elements/', {
            "name": "email",
            "data_type": "string",
            "dataset": dataset['id']
        })

        response = self.client.post('/api/elements/', {
            "name": "email",
            "data_type": "string",
            "dataset": dataset['id']
        })

        self.assertNotEqual(response.status_code, 201)
