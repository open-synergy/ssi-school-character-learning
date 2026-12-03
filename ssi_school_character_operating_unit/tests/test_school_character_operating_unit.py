# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolCharacterOperatingUnit(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Test operating unit visibility of character master data."""

    def test_school_character_operating_unit_visibility(self):
        """Run the visibility scenario YAML for the character masters."""
        self.run_yaml_scenario("test_data_school_character_operating_unit.yaml")
