from django.contrib.contenttypes.fields import GenericForeignKey


class GenericMediaObject:
    def __init__(self, obj, properties=None):
        self.object = obj 
        self.properties = properties or {} # Media object doesn't have to have properties

    def get(self, key, default=None):
        return self.properties.get(key, default)
    
    def __bool__(self):
        return bool(self.object or self.properties)

class GenericMediaReference:
    def __init__(self, ct_field='content_type', fk_field='object_id', properties_field='properties'):
        self.ct_field = ct_field
        self.fk_field = fk_field
        self.properties_field = properties_field
        self.generic_fk = GenericForeignKey(ct_field, fk_field)

    def contribute_to_class(self, cls, name):
        self.name = name
        self.model = cls

        self.generic_fk.contribute_to_class(cls, f"{name}_internal")

        setattr(cls, name, self)

    def __get__(self, instance, owner):
        if instance is None:
            return self 
        
        obj = self.generic_fk.__get__(instance, owner)
        properties = getattr(instance, self.properties_field, {}) or {}

        return GenericMediaObject(obj, properties)

    def __set__(self, instance, value):
        if value is None:
            self.generic_fk.__set__(instance, None)
            setattr(instance, self.properties_field, {})
            return

        if isinstance(value, tuple):
            obj, properties = value
        else:
            obj, properties = value, {}

        self.generic_fk.__set__(instance, obj)
        setattr(instance, self.properties_field, properties)

