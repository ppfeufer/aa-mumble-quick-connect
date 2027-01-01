"""
Test auth_hooks
"""

# Standard Library
from http import HTTPStatus

# Django
from django.test import modify_settings
from django.urls import reverse

# Alliance Auth
from allianceauth.tests.auth_utils import AuthUtils
from allianceauth.utils.testing import NoSocketsTestCase

# AA Mumble Quick Connect
from aa_mumble_quick_connect.tests.fixtures.randomise import random_id


class TestMumbleQuickConnectAccess(NoSocketsTestCase):
    """
    Test access
    """

    def setUp(self) -> None:
        """
        Set up groups and users
        """

        super().setUp()

        self.user_1001 = AuthUtils.create_member(username="Jean-Luc_Picard")
        AuthUtils.add_main_character_2(
            user=self.user_1001,
            name="Jean-Luc Picard",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )
        self.user_1001 = AuthUtils.add_permissions_to_user(
            perms=[
                AuthUtils.get_permission_by_name(
                    perm="aa_mumble_quick_connect.basic_access"
                ),
                AuthUtils.get_permission_by_name(perm="mumble.access_mumble"),
            ],
            user=self.user_1001,
        )

        self.user_1002 = AuthUtils.create_member(username="William_Riker")
        AuthUtils.add_main_character_2(
            user=self.user_1002,
            name="William Riker",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )
        self.user_1002 = AuthUtils.add_permissions_to_user(
            perms=[
                AuthUtils.get_permission_by_name(perm="mumble.access_mumble"),
            ],
            user=self.user_1002,
        )

        self.user_1003 = AuthUtils.create_member(username="Worf")
        AuthUtils.add_main_character_2(
            user=self.user_1003,
            name="Worf",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )
        self.user_1003 = AuthUtils.add_permissions_to_user(
            perms=[
                AuthUtils.get_permission_by_name(
                    perm="aa_mumble_quick_connect.basic_access"
                ),
            ],
            user=self.user_1003,
        )

        self.user_1004 = AuthUtils.create_member(username="Wesley_Crusher")
        AuthUtils.add_main_character_2(
            user=self.user_1004,
            name="Wesley Crusher",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )

        self.html_menu = f"""
            <li class="d-flex flex-wrap m-2 p-2 pt-0 pb-0 mt-0 mb-0 me-0 pe-0">
                <i class="nav-link fa-solid fa-headphones-simple fa-fw align-self-center me-3 active"></i>
                <a class="nav-link flex-fill align-self-center me-auto active" href="{reverse('aa_mumble_quick_connect:index')}">
                    Mumble Quick Connect
                </a>
            </li>
        """

        self.header_top = '<div class="navbar-brand">Mumble Quick Connect</div>'

    @modify_settings(INSTALLED_APPS={"append": "allianceauth.services.modules.mumble"})
    def test_access_for_user_with_permission(self):
        """
        Test access for user with permission

        :return:
        :rtype:
        """

        self.client.force_login(user=self.user_1001)

        response = self.client.get(
            path=reverse(viewname="aa_mumble_quick_connect:index")
        )

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)
        self.assertInHTML(
            needle=self.html_menu,
            haystack=response.content.decode(response.charset),
        )
        self.assertInHTML(
            needle=self.header_top,
            haystack=response.content.decode(response.charset),
        )

    @modify_settings(INSTALLED_APPS={"append": "allianceauth.services.modules.mumble"})
    def test_access_for_user_with_just_mumble_permission(self):
        """
        Test access for user with just mumble permission

        :return:
        :rtype:
        """

        self.client.force_login(user=self.user_1002)

        response = self.client.get(
            path=reverse(viewname="aa_mumble_quick_connect:index")
        )

        self.assertEqual(first=response.status_code, second=HTTPStatus.FOUND)
        self.assertNotIn(
            member=self.html_menu,
            container=response.content.decode(response.charset),
        )
        self.assertNotIn(
            member=self.header_top,
            container=response.content.decode(response.charset),
        )

    @modify_settings(INSTALLED_APPS={"append": "allianceauth.services.modules.mumble"})
    def test_access_for_user_with_just_aa_mumble_quick_connect_permission(self):
        """
        Test access for user with just aa_mumble_quick_connect permission

        :return:
        :rtype:
        """

        self.client.force_login(user=self.user_1003)

        response = self.client.get(
            path=reverse(viewname="aa_mumble_quick_connect:index")
        )

        self.assertEqual(first=response.status_code, second=HTTPStatus.FOUND)
        self.assertNotIn(
            member=self.html_menu,
            container=response.content.decode(response.charset),
        )
        self.assertNotIn(
            member=self.header_top,
            container=response.content.decode(response.charset),
        )

    @modify_settings(INSTALLED_APPS={"append": "allianceauth.services.modules.mumble"})
    def test_access_for_user_without_permission(self):
        """
        Test access for user without permission

        :return:
        :rtype:
        """

        self.client.force_login(user=self.user_1004)

        response = self.client.get(
            path=reverse(viewname="aa_mumble_quick_connect:index")
        )

        self.assertEqual(first=response.status_code, second=HTTPStatus.FOUND)
        self.assertNotIn(
            member=self.html_menu,
            container=response.content.decode(response.charset),
        )
        self.assertNotIn(
            member=self.header_top,
            container=response.content.decode(response.charset),
        )
