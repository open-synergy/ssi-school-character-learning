# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase
from psycopg2 import IntegrityError

from odoo.tests import tagged
from odoo.tools import mute_logger


@tagged("post_install", "-at_install")
class TestSchoolCharacterDeleteRestriction(YamlTransactionCase):
    """Deletion of a construct and of a referenced sub-construct."""

    def test_delete_construct_with_content(self):
        """Run the scenario that deletes a construct and its content.

        :return: nothing
        """
        self.run_yaml_scenario("test_data_school_character_delete_restriction.yaml")

    @mute_logger("odoo.sql_db")
    def test_delete_referenced_subconstruct(self):
        """Reject deleting a sub-construct that an indicator references.

        Pure Python because of trigger ``P5`` and limitation ``L-22``:
        ``psycopg2.IntegrityError`` is outside the error types that
        ``expect_error`` understands.

        :return: nothing
        """
        env = self.env
        construct = env["school_character_construct"].create(
            {"name": "Construct DR", "code": "CON-DR1"}
        )
        subconstruct = env["school_character_subconstruct"].create(
            {"name": "Sub DR", "code": "SC-DR1", "construct_id": construct.id}
        )
        indicator = env["school_character_indicator"].create(
            {
                "name": "Indicator DR",
                "code": "IND-DR1",
                "construct_id": construct.id,
                "subconstruct_id": subconstruct.id,
            }
        )
        with self.assertRaises(IntegrityError):
            with env.cr.savepoint():
                subconstruct.unlink()
        indicator.invalidate_cache()
        self.assertEqual(indicator.subconstruct_id, subconstruct)
