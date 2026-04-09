from filer.models import Image as FilerImage
from .backends.filer import FilderImageBackend

class ImageContract:
    def get_src(self, obj, **kwargs):
        raise NotImplementedError

    def get_alt(self, obj):
        return ""

    def get_width(self, obj):
        return None

    def get_height(self, obj):
        return None

    def get_srcset(self, obj, **kwargs):
        return None
    