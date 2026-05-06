from filer.models import Image as FilerImage
from .base import BaseMediaBackend

class FilerImageBackend(BaseMediaBackend):

    BACKEND_NAME = "filer"

    @classmethod
    def matches(cls, media_object):
        if not media_object:
            return False
        return isinstance(media_object.object, FilerImage)
    
    def get_src(self, media_object):
        return media_object.object.url
    
    
    def get_dimensions(self, media_object):
        image = media_object.object

        return (
            image.width,
            image.height,
        )
