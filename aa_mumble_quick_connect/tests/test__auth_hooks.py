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


class TestAaMumbleQuickConnectMenuItem(NoSocketsTestCase):
    """
    Test the app hook into allianceauth
    """

    def setUp(self) -> None:
        """
        Set up groups and users

        :return:
        :rtype:
        """

        super().setUp()

        # User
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

        self.user_1002 = AuthUtils.create_member(username="Wesley_Crusher")
        AuthUtils.add_main_character_2(
            user=self.user_1002,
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
                <i class="nav-link fa-solid fa-headphones-simple fa-fw align-self-center me-3 "></i>
                <a class="nav-link flex-fill align-self-center me-auto" href="{reverse('aa_mumble_quick_connect:index')}">
                    Mumble Quick Connect
                </a>
            </li>
        """

    @modify_settings(INSTALLED_APPS={"append": "allianceauth.services.modules.mumble"})
    def test_render_hook_success(self):
        """
        Test should show the link to the app for users with the correct permissions

        :return:
        :rtype:
        """

        self.client.force_login(user=self.user_1001)

        response = self.client.get(path=reverse(viewname="authentication:dashboard"))

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)
        self.assertContains(response=response, text=self.html_menu, html=True)

    @modify_settings(INSTALLED_APPS={"append": "allianceauth.services.modules.mumble"})
    def test_render_hook_fail(self):
        """
        Test should not show the link to the app for users without the correct permissions

        :return:
        :rtype:
        """

        self.client.force_login(user=self.user_1002)

        response = self.client.get(path=reverse(viewname="authentication:dashboard"))

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)
        self.assertNotContains(response=response, text=self.html_menu, html=True)

    @modify_settings(INSTALLED_APPS={"remove": "allianceauth.services.modules.mumble"})
    def test_mumble_service_not_installed(self):
        """
        Test should not show the link to the app when the Mumble service is not installed

        :return:
        :rtype:
        """

        self.client.force_login(user=self.user_1001)

        response = self.client.get(path=reverse(viewname="authentication:dashboard"))

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)
        self.assertNotContains(response=response, text=self.html_menu, html=True)
