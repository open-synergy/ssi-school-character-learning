# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolAcademicCharacter(YamlTransactionCase):
    """Run the YAML scenarios for ``ssi_school_academic_character``."""

    def test_school_academic_character(self):
        """Run the report card link, approval and journal evidence scenarios."""
        self.run_yaml_scenario("test_school_academic_character.yaml")
