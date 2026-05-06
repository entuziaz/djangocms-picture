from filer.models import Image as FilerImage
from .base import BaseMediaBackend

class FilerImageBackend(BaseMediaBackend):

    BACKEND_NAME = "filer"

    @classmethod
    def matches(cls, media_object):
        if not media_object:
            return False
        return isinstance(media_object.object, FilerImage)
    
    def get_src(self, obj, **kwargs):
        return obj.url
    
    def get_width(self, obj):
        return obj.width
    
    def get_height(self, obj):
        return obj.height 
