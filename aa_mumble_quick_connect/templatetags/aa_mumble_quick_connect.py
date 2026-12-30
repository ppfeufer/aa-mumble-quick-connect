"""
Template tags for the aa-mumble-quick-connect app.
"""

# Third Party
from sri.templatetags import sri

# Django
from django import template
from django.conf import settings
from django.forms.utils import flatatt

# Alliance Auth
from allianceauth.authentication.models import User

register = template.Library()


@register.simple_tag
def aa_mumble_quick_connect_link(channel_url: str, user: User) -> str:
    """
    Generate a Mumble quick connect link with the user's Mumble username.

    :param channel_url: The base Mumble channel URL.
    :type channel_url: str
    :param user: The Django user object.
    :type user: User
    :return: The Mumble quick connect link with the user's username.
    :rtype: str
    """

    try:
        # Add the user's Mumble username to the channel URL.
        return channel_url.replace("mumble://", f"mumble://{user.mumble.username}@")
    except AttributeError:
        # If the user does not have a Mumble username or the channel URL is invalid, return the original URL.
        return channel_url


@register.simple_tag
def mumble_quick_connect_sri(path: str) -> str:
    """
    Template tag :: get SRI attributes for a static file
    example: <script src="{% static 'js/app.js' %}" {% mumble_quick_connect_sri 'js/app.js' %}></script>

    :param path:
    :return:
    """

    if hasattr(sri, "sri_attrs"):
        return sri.sri_attrs(path)

    # AA 5 uses django-sri < 1, which provides the hash separately.
    if not getattr(settings, "USE_SRI", not settings.DEBUG):
        return ""

    return flatatt(
        {"integrity": sri.sri_integrity_static(path), "crossorigin": "anonymous"}
    )
