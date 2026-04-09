from filer.models import Image as FilerImage
from .backends.filer import FilerImageBackend

def get_backend(obj):
    if isinstance(obj, FilerImage):
        return FilerImageBackend()
    
    return None
