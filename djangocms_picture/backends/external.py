from ..backends import BaseMediaBackend


class ExternalImageBackend(BaseMediaBackend):

    BACKEND_NAME = "external"

    @classmethod
    def matches(cls, media_object):
        if not media_object:
            return False

        return media_object.get("backend") == cls.BACKEND_NAME and bool(
            media_object.get("url")
        )

    def get_src(self, media_object):
        return media_object.get("url", "")

    def get_dimensions(self, media_object):
        width = media_object.get("width")
        height = media_object.get("height")

        return width, height