# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolCharacterCurriculum(YamlTransactionCase):
    """Run the YAML scenarios for ``school_character_curriculum``."""

    def test_school_character_curriculum(self):
        """Run the full create/confirm/approve/done/cancel scenarios."""
        self.run_yaml_scenario("test_data_school_character_curriculum.yaml")

    def test_school_character_curriculum_access(self):
        """Run the group, record rule and approval access scenarios."""
        self.run_yaml_scenario("test_data_school_character_curriculum_access.yaml")
