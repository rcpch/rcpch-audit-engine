from django.core.exceptions import ValidationError
from django.forms import ModelChoiceField
from django.http import Http404

from ..models import Organisation


def selected_centre(value, *, exclude_pk=None):
    """Accept only organisations available in the centre selector."""
    choices = Organisation.objects.get_organisation_list(exclude_pk=exclude_pk)
    try:
        return ModelChoiceField(queryset=choices).clean(value)
    except ValidationError as exc:
        raise Http404 from exc
