from easy_thumbnails.files import get_thumbnailer

class FilerImageBackend:
    
    def get_src(self, obj, **kwargs):
        return obj.url
    
    def get_width(self, obj):
        return obj.width
    
    def get_height(self, obj):
        return obj.height 
