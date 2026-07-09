from django.http import Http404
from mongoengine.errors import DoesNotExist, ValidationError


def get_document_or_404(document_class, **kwargs):
    """
    Get a MongoEngine document by kwargs lookup, or raise Http404 if it does not exist
    or if the query raises a validation error (e.g. invalid ObjectId format).
    """
    try:
        return document_class.objects.get(**kwargs)
    except (DoesNotExist, ValidationError) as e:
        raise Http404(f"{document_class.__name__} matching query does not exist: {e}")
