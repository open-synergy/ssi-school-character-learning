# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolCharacterNarrative(YamlTransactionCase):
    """Run the YAML scenarios of the character narrative (KAPIL)."""

    def test_school_character_narrative(self):
        """Run the period, generate, review, recap, banner and access scenarios."""
        self.run_yaml_scenario("test_school_character_narrative.yaml")
