from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase

from filer.models import Image as FilerImage

from djangocms_picture.backend_registry import get_backend
from djangocms_picture.backends.filer import FilerImageBackend
from djangocms_picture.fields import GenericMediaObject


class FilerImageBackendTests(TestCase):

    def setUp(self):
        self.image = FilerImage.objects.create(
            original_filename="test.jpg",
            file=SimpleUploadedFile(
                name="test.jpg",
                content=b"filecontent",
                content_type="image/jpeg",
            ),
        )

    def test_matches_filer_image(self):
        media = GenericMediaObject(
            obj=self.image,
            properties={},
        )

        self.assertTrue(
            FilerImageBackend.matches(media)
        )

    def test_get_src_returns_image_url(self):
        media = GenericMediaObject(
            obj=self.image,
            properties={},
        )

        backend = FilerImageBackend()

        self.assertEqual(
            backend.get_src(media),
            self.image.url,
        )

    def test_get_dimensions_returns_width_and_height(self):
        media = GenericMediaObject(
            obj=self.image,
            properties={},
        )

        backend = FilerImageBackend()

        width, height = backend.get_dimensions(media)

        self.assertEqual(width, self.image.width)
        self.assertEqual(height, self.image.height)

    def test_registry_returns_filer_backend(self):
        media = GenericMediaObject(
            obj=self.image,
            properties={},
        )

        backend = get_backend(media)

        self.assertIsInstance(
            backend,
            FilerImageBackend,
        )
