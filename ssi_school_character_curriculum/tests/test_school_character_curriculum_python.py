# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase
from psycopg2 import IntegrityError

from odoo.tests import tagged
from odoo.tools import mute_logger


@tagged("post_install", "-at_install")
class TestSchoolCharacterCurriculumPython(YamlTransactionCase):
    """Cover the behaviour that the YAML scenarios cannot express."""

    def setUp(self):
        """Create a draft curriculum map with its referenced master data."""
        super().setUp()
        profile = self.env["school_character_profile"].create(
            {"name": "CCM Python Profile", "code": "CCM-PY-PROF"}
        )
        construct = self.env["school_character_construct"].create(
            {
                "name": "CCM Python Construct",
                "code": "CCM-PY-CON",
                "profile_id": profile.id,
            }
        )
        self.subconstruct = self.env["school_character_subconstruct"].create(
            {
                "name": "CCM Python Sub-construct",
                "code": "CCM-PY-SUB",
                "construct_id": construct.id,
            }
        )
        self.indicator = self.env["school_character_indicator"].create(
            {
                "name": "CCM Python Indicator",
                "code": "CCM-PY-IND",
                "construct_id": construct.id,
            }
        )
        academic_year = self.env["school_academic_year"].create(
            {
                "name": "CCM Python AY",
                "code": "CCM-PY-AY",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        self.curriculum = self.env["school_character_curriculum"].create(
            {
                "academic_year_id": academic_year.id,
                "profile_id": profile.id,
                "line_ids": [
                    (
                        0,
                        0,
                        {
                            "construct_id": construct.id,
                            "subconstruct_id": self.subconstruct.id,
                            "indicator_ids": [(6, 0, self.indicator.ids)],
                        },
                    ),
                    (0, 0, {"construct_id": construct.id}),
                ],
            }
        )
        self.line = self.curriculum.line_ids.filtered("subconstruct_id")
        self.plain_line = self.curriculum.line_ids - self.line

    def test_line_name_get(self):
        """Build the line name with and without a sub-construct.

        Pure Python -- trigger P1 (L-01: the ``call`` action discards the
        return value of ``name_get``).
        """
        base = "%s - CCM Python Construct" % self.curriculum.name
        self.assertEqual(self.plain_line.name_get()[0][1], base)
        self.assertEqual(
            self.line.name_get()[0][1],
            "%s / CCM Python Sub-construct" % base,
        )

    def test_line_name_search(self):
        """Find curriculum lines by construct or sub-construct name.

        Pure Python -- trigger P1 (L-01: the ``call`` action discards the
        return value of ``name_search``).
        """
        model = self.env["school_character_curriculum.line"]
        ids = [res[0] for res in model.name_search("CCM Python Construct")]
        self.assertEqual(sorted(ids), sorted(self.curriculum.line_ids.ids))
        ids = [res[0] for res in model.name_search("CCM Python Sub-construct")]
        self.assertEqual(ids, self.line.ids)

    @mute_logger("odoo.sql_db")
    def test_unlink_used_subconstruct_is_rejected(self):
        """Reject deleting a sub-construct still used by a curriculum line.

        Pure Python -- trigger P5 (L-22: ``psycopg2.IntegrityError`` is
        outside the types accepted by ``expect_error``).
        """
        with self.assertRaises(IntegrityError), self.cr.savepoint():
            self.subconstruct.unlink()
        self.line.invalidate_cache()
        self.assertEqual(self.line.subconstruct_id, self.subconstruct)

    @mute_logger("odoo.sql_db")
    def test_unlink_used_indicator_is_rejected(self):
        """Reject deleting an indicator still used by a curriculum line.

        Pure Python -- trigger P5 (L-22: ``psycopg2.IntegrityError`` is
        outside the types accepted by ``expect_error``).
        """
        with self.assertRaises(IntegrityError), self.cr.savepoint():
            self.indicator.unlink()
        self.line.invalidate_cache()
        self.assertEqual(self.line.indicator_ids, self.indicator)
