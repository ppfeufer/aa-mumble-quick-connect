"""
Test the apps' template tags
"""

# Standard Library
from types import SimpleNamespace
from unittest.mock import MagicMock, Mock, patch

# Django
from django.test import override_settings

# Alliance Auth
from allianceauth.authentication.models import User
from allianceauth.utils.testing import NoSocketsTestCase

# AA Mumble Quick Connect
from aa_mumble_quick_connect.templatetags.aa_mumble_quick_connect import (
    aa_mumble_quick_connect_link,
    mumble_quick_connect_sri,
)


class TestMumbleQuickConnectSri(NoSocketsTestCase):
    """
    Test the mumble_quick_connect_sri template tag
    """

    @patch("aa_mumble_quick_connect.templatetags." "aa_mumble_quick_connect.sri")
    def test_uses_sri_attrs_when_available(self, mock_sri) -> None:
        """
        Test the django-sri >= 1 sri_attrs branch
        """

        mock_sri.sri_attrs.return_value = (
            'integrity="sha384-test" crossorigin="anonymous"'
        )

        result = mumble_quick_connect_sri(path="css/aa-mumble-quick-connect.min.css")

        self.assertEqual(
            first=result,
            second='integrity="sha384-test" crossorigin="anonymous"',
        )
        mock_sri.sri_attrs.assert_called_once_with(
            "css/aa-mumble-quick-connect.min.css"
        )

    @override_settings(USE_SRI=False)
    @patch(
        "aa_mumble_quick_connect.templatetags." "aa_mumble_quick_connect.sri",
        new=SimpleNamespace(),
    )
    def test_returns_empty_when_sri_disabled(self) -> None:
        """
        Test the legacy branch with SRI disabled
        """

        result = mumble_quick_connect_sri(path="css/aa-mumble-quick-connect.min.css")

        self.assertEqual(first=result, second="")

    @override_settings(USE_SRI=True)
    @patch("aa_mumble_quick_connect.templatetags." "aa_mumble_quick_connect.flatatt")
    def test_returns_integrity_attributes_when_sri_enabled(self, mock_flatatt) -> None:
        """
        Test the legacy branch with SRI enabled
        """

        mock_flatatt.return_value = 'integrity="sha384-test" crossorigin="anonymous"'
        mock_sri_integrity_static = MagicMock(return_value="sha384-test")
        legacy_sri = SimpleNamespace(sri_integrity_static=mock_sri_integrity_static)

        with patch(
            "aa_mumble_quick_connect.templatetags." "aa_mumble_quick_connect.sri",
            new=legacy_sri,
        ):
            result = mumble_quick_connect_sri(
                path="css/aa-mumble-quick-connect.min.css"
            )

        self.assertEqual(
            first=result,
            second='integrity="sha384-test" crossorigin="anonymous"',
        )
        mock_sri_integrity_static.assert_called_once_with(
            "css/aa-mumble-quick-connect.min.css"
        )
        mock_flatatt.assert_called_once_with(
            {"integrity": "sha384-test", "crossorigin": "anonymous"}
        )


class TestAaMumbleQuickConnectLink(NoSocketsTestCase):
    """
    Test aa_mumble_quick_connect template tag
    """

    def test_creates_link_with_valid_channel_url_and_user(self):
        """
        Test that the function creates a link with valid channel_url and user

        :return:
        :rtype:
        """

        user = Mock(spec=User)
        user.mumble.username = "mumbleuser"
        channel_url = "mumble://example.com/room"

        result = aa_mumble_quick_connect_link(channel_url, user)

        self.assertEqual(result, "mumble://mumbleuser@example.com/room")

    def test_returns_none_if_channel_url_is_none(self):
        """
        Test that the function returns None if channel_url is None

        :return:
        :rtype:
        """

        user = Mock(spec=User)
        user.mumble.username = "mumbleuser"

        result = aa_mumble_quick_connect_link(None, user)

        self.assertIsNone(result)

    def test_returns_original_url_if_user_has_no_mumble(self):
        """
        Test that the function returns the original URL if user has no mumble attribute

        :return:
        :rtype:
        """

        user = Mock(spec=User)

        del user.mumble  # Remove the attribute to simulate absence

        channel_url = "mumble://example.com/room"
        result = aa_mumble_quick_connect_link(channel_url, user)

        self.assertEqual(result, channel_url)

    def test_returns_original_url_if_user_is_none(self):
        """
        Test that the function returns the original URL if user is None

        :return:
        :rtype:
        """

        channel_url = "mumble://example.com/room"
        result = aa_mumble_quick_connect_link(channel_url, None)

        self.assertEqual(result, channel_url)

    def test_returns_original_url_if_channel_url_does_not_contain_mumble_prefix(self):
        """
        Test that the function returns the original URL if channel_url does not contain mumble:// prefix

        :return:
        :rtype:
        """

        user = Mock(spec=User)
        user.mumble.username = "mumbleuser"
        channel_url = "https://example.com/room"

        result = aa_mumble_quick_connect_link(channel_url, user)

        self.assertEqual(result, channel_url)
