from abc import ABC, abstractmethod


class BaseMediaBackend(ABC):

    @classmethod
    @abstractmethod
    def matches(cls, media_object):
        raise NotImplementedError

    @abstractmethod
    def get_src(self, media_object):
        raise NotImplementedError

    def get_dimensions(self, media_object):
        return (
            media_object.get("width"),
            media_object.get("height"),
        )
    
    def get_alt(self, media_object):    
        return media_object.get("alt", "")

    def get_srcset(self, media_object):
        return None