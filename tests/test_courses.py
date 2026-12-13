import json

import pytest
from faker import Faker

# from django.test import override_settings

from courses.models import Author, Course


@pytest.mark.django_db
# @override_settings(NPLUSONE_RAISE=True)
@pytest.mark.parametrize("course_count", [1, 2])
def test_number_of_sql_queries_all_courses(
    client, django_assert_num_queries, course_count
):
    fake = Faker()
    for _ in range(course_count):
        author = Author.objects.create(name=fake.name())
        Course.objects.create(title=fake.sentence(nb_words=4), author=author)

    with django_assert_num_queries(1):
        res = client.get("/courses/")

    assert res.status_code == 200
    assert len(json.loads(res.content)) == course_count
