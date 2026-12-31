# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase
from psycopg2 import IntegrityError

from odoo.tests import tagged
from odoo.tools import mute_logger


@tagged("post_install", "-at_install")
class TestSchoolCharacterMasterRestrict(YamlTransactionCase):
    """Check that masters used by an observation cannot be deleted."""

    def setUp(self):
        """Create the character masters and student used by the tests."""
        super().setUp()
        profile = self.env["school_character_profile"].create(
            {"name": "RESTRICT Profile", "code": "RESTRICT-PROF"}
        )
        self.construct = self.env["school_character_construct"].create(
            {
                "name": "RESTRICT Construct",
                "code": "RESTRICT-CON",
                "profile_id": profile.id,
            }
        )
        grade_type = self.env["school_grade_type"].create(
            {"name": "RESTRICT Grade Type", "code": "RESTRICT-GT", "sequence": 10}
        )
        school = self.env["school"].create(
            {
                "name": "RESTRICT School",
                "code": "RESTRICT-SCH",
                "grade_type_id": grade_type.id,
            }
        )
        contact = self.env["res.partner"].create({"name": "RESTRICT Contact"})
        self.student = self.env["school_student"].create(
            {
                "name": "RESTRICT Student",
                "code": "RESTRICT-STU",
                "contact_id": contact.id,
                "school_id": school.id,
            }
        )
        self.indicator = self.env["school_character_indicator"].create(
            {
                "name": "RESTRICT Honest Reporting",
                "code": "RESTRICT-IND",
                "construct_id": self.construct.id,
            }
        )

    def test_unlink_used_subconstruct_is_refused(self):
        """Check a sub-construct used by an observation is not deleted.

        Pure Python -- trigger P5 (L-22: ``psycopg2.IntegrityError`` is
        outside the exception types ``expect_error`` accepts).
        """
        subconstruct = self.env["school_character_subconstruct"].create(
            {
                "name": "Restrict Sub-construct",
                "code": "RESTRICT-SUB",
                "construct_id": self.construct.id,
            }
        )
        observation = self.env["school_character_observation"].create(
            {
                "student_id": self.student.id,
                "construct_id": self.construct.id,
                "subconstruct_id": subconstruct.id,
                "date": "2026-09-30",
            }
        )

        with mute_logger("odoo.sql_db"), self.assertRaises(IntegrityError):
            with self.env.cr.savepoint():
                subconstruct.unlink()

        observation.invalidate_cache()
        self.assertEqual(observation.subconstruct_id, subconstruct)

    def test_unlink_used_indicator_is_refused(self):
        """Check an indicator used by an evidence entry is not deleted.

        Pure Python -- trigger P5 (L-22: ``psycopg2.IntegrityError`` is
        outside the exception types ``expect_error`` accepts).
        """
        observation = self.env["school_character_observation"].create(
            {
                "student_id": self.student.id,
                "construct_id": self.construct.id,
                "date": "2026-09-30",
            }
        )
        evidence = self.env["school_character_observation.evidence"].create(
            {
                "observation_id": observation.id,
                "date": "2026-08-15",
                "indicator_id": self.indicator.id,
            }
        )

        with mute_logger("odoo.sql_db"), self.assertRaises(IntegrityError):
            with self.env.cr.savepoint():
                self.indicator.unlink()

        evidence.invalidate_cache()
        self.assertEqual(evidence.indicator_id, self.indicator)
