import pytest


@pytest.fixture(autouse=True)
def use_normal_static_storage(settings):

    settings.STORAGES = {
        **settings.STORAGES,
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
        },
    }