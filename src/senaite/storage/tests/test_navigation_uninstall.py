# -*- coding: utf-8 -*-
from plone.app.testing import setRoles
from plone.app.testing import TEST_USER_ID
from senaite.storage.tests.base import SimpleTestCase


class TestNavigationUninstall(SimpleTestCase):

    def test_remove_navigation(self):
        portal = self.portal
        setRoles(portal, TEST_USER_ID, ["Manager"])
        setup = portal.setup
        setup.setSidebarFolders(("worksheets", "senaite_storage", "clients"))
        portal.portal_setup.runAllImportStepsFromProfile(
            "profile-senaite.storage:uninstall")
        self.assertEqual(setup.getSidebarFolders(), ("worksheets", "clients"))
        self.assertIn("senaite_storage", portal.objectIds())
