# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase
from psycopg2 import IntegrityError

from odoo.tests import tagged
from odoo.tools import mute_logger


@tagged("post_install", "-at_install")
class TestSchoolCharacterActivityPython(YamlTransactionCase):
    """Cover the behaviour that the YAML scenarios cannot express."""

    def setUp(self):
        """Create a draft activity with its referenced master data."""
        super().setUp()
        profile = self.env["school_character_profile"].create(
            {"name": "CLA Python Profile", "code": "CLA-PY-PROF"}
        )
        construct = self.env["school_character_construct"].create(
            {
                "name": "CLA Python Construct",
                "code": "CLA-PY-CON",
                "profile_id": profile.id,
            }
        )
        self.subconstruct = self.env["school_character_subconstruct"].create(
            {
                "name": "CLA Python Sub-construct",
                "code": "CLA-PY-SUB",
                "construct_id": construct.id,
            }
        )
        self.indicator = self.env["school_character_indicator"].create(
            {
                "name": "CLA Python Indicator",
                "code": "CLA-PY-IND",
                "construct_id": construct.id,
            }
        )
        self.activity = self.env["school_character_activity"].create(
            {
                "construct_id": construct.id,
                "subconstruct_id": self.subconstruct.id,
                "alignment_ids": [
                    (0, 0, {"indicator_id": self.indicator.id}),
                    (0, 0, {"objective_rbt": "Line without indicator."}),
                ],
            }
        )
        self.line = self.activity.alignment_ids.filtered("indicator_id")
        self.empty_line = self.activity.alignment_ids - self.line

    def test_alignment_name_get(self):
        """Build the alignment name from the activity and indicator.

        Pure Python -- trigger P1 (L-01: the ``call`` action discards the
        return value of ``name_get``).
        """
        number = self.activity.name
        self.assertEqual(
            self.line.name_get()[0][1],
            "%s - %s" % (number, self.indicator.display_name),
        )
        self.assertEqual(self.empty_line.name_get()[0][1], "%s - /" % number)

    def test_alignment_name_search(self):
        """Find an alignment line by indicator name or code.

        Pure Python -- trigger P1 (L-01: the ``call`` action discards the
        return value of ``name_search``).
        """
        model = self.env["school_character_activity.alignment"]
        for term in ("CLA Python Indicator", "CLA-PY-IND"):
            ids = [res[0] for res in model.name_search(term)]
            self.assertEqual(ids, self.line.ids)

    @mute_logger("odoo.sql_db")
    def test_unlink_used_subconstruct_is_rejected(self):
        """Reject deleting a sub-construct still used by an activity.

        Pure Python -- trigger P5 (L-22: ``psycopg2.IntegrityError`` is
        outside the types accepted by ``expect_error``).
        """
        with self.assertRaises(IntegrityError), self.cr.savepoint():
            self.subconstruct.unlink()
        self.activity.invalidate_cache()
        self.assertEqual(self.activity.subconstruct_id, self.subconstruct)

    @mute_logger("odoo.sql_db")
    def test_unlink_used_indicator_is_rejected(self):
        """Reject deleting an indicator still used by an alignment line.

        Pure Python -- trigger P5 (L-22: ``psycopg2.IntegrityError`` is
        outside the types accepted by ``expect_error``).
        """
        with self.assertRaises(IntegrityError), self.cr.savepoint():
            self.indicator.unlink()
        self.line.invalidate_cache()
        self.assertEqual(self.line.indicator_id, self.indicator)
