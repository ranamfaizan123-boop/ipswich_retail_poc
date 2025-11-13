import pytest
from django.urls import reverse

@pytest.mark.django_db
def test_products_list_view(client):
    url = reverse("products:list")
    response = client.get(url)
    assert response.status_code == 200
