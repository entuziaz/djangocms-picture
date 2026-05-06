from django.test import TestCase

from djangocms_picture.fields import GenericMediaObject
from djangocms_picture.backends.external import ExternalImageBackend
from djangocms_picture.backend_registry import get_backend


class ExternalImageBackendTests(TestCase):

    def setUp(self):
        self.valid_url = "https://example.com/test-image.jpg"

    def test_matches_valid_external_backend(self):
        media = GenericMediaObject(
            obj=None,
            properties={
                "backend": "external",
                "url": self.valid_url,
                "width": 300,
                "height": 200,
            },
        )

        self.assertTrue(ExternalImageBackend.matches(media))

    def test_does_not_match_without_backend_name(self):
        media = GenericMediaObject(
            obj=None,
            properties={
                "url": self.valid_url,
            },
        )

        self.assertFalse(ExternalImageBackend.matches(media))

    def test_does_not_match_without_url(self):
        media = GenericMediaObject(
            obj=None,
            properties={
                "backend": "external",
            },
        )

        self.assertFalse(ExternalImageBackend.matches(media))

    def test_get_src_returns_url(self):
        media = GenericMediaObject(
            obj=None,
            properties={
                "backend": "external",
                "url": self.valid_url,
            },
        )

        backend = ExternalImageBackend()

        self.assertEqual(
            backend.get_src(media),
            self.valid_url,
        )

    def test_get_dimensions_returns_metadata(self):
        media = GenericMediaObject(
            obj=None,
            properties={
                "backend": "external",
                "url": self.valid_url,
                "width": 640,
                "height": 480,
            },
        )

        backend = ExternalImageBackend()

        self.assertEqual(
            backend.get_dimensions(media),
            (640, 480),
        )

    def test_registry_returns_external_backend(self):
        media = GenericMediaObject(
            obj=None,
            properties={
                "backend": "external",
                "url": self.valid_url,
            },
        )

        backend = get_backend(media)

        self.assertIsInstance(backend, ExternalImageBackend)

    def test_registry_returns_none_for_unknown_backend(self):
        media = GenericMediaObject(
            obj=None,
            properties={
                "backend": "unknown",
                "url": self.valid_url,
            },
        )

        backend = get_backend(media)

        self.assertIsNone(backend)

    def test_registry_returns_none_for_empty_media(self):
        backend = get_backend(None)

        self.assertIsNone(backend)