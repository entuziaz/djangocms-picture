# from filer.models import Image as FilerImage
from .backends.external import ExternalImageBackend
from .backends.filer import FilerImageBackend


REGISTERED_BACKENDS = [
    ExternalImageBackend,
    FilerImageBackend
]

def get_backend(media_object):

    if not media_object:
        return None
    
    for backend_cls in REGISTERED_BACKENDS:
        if backend_cls.matches(media_object):
            return backend_cls()
        
    return None

