# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolCharacterLineName(YamlTransactionCase):
    """Check the display names of evidence entries and rating lines."""

    def setUp(self):
        """Create the character masters and student used by the tests."""
        super().setUp()
        profile = self.env["school_character_profile"].create(
            {"name": "NAME Profile", "code": "NAME-PROF"}
        )
        self.construct = self.env["school_character_construct"].create(
            {
                "name": "NAME Construct",
                "code": "NAME-CON",
                "profile_id": profile.id,
            }
        )
        grade_type = self.env["school_grade_type"].create(
            {"name": "NAME Grade Type", "code": "NAME-GT", "sequence": 10}
        )
        school = self.env["school"].create(
            {
                "name": "NAME School",
                "code": "NAME-SCH",
                "grade_type_id": grade_type.id,
            }
        )
        contact = self.env["res.partner"].create({"name": "NAME Contact"})
        self.student = self.env["school_student"].create(
            {
                "name": "NAME Student",
                "code": "NAME-STU",
                "contact_id": contact.id,
                "school_id": school.id,
            }
        )
        self.indicator = self.env["school_character_indicator"].create(
            {
                "name": "NAME Honest Reporting",
                "code": "NAME-IND",
                "construct_id": self.construct.id,
            }
        )

    def test_evidence_name_get_and_name_search(self):
        """Check the evidence display name and searching by indicator.

        Pure Python -- trigger P1 (L-01: the return value of ``name_get``
        and ``name_search`` cannot be asserted from YAML).
        """
        observation = self.env["school_character_observation"].create(
            {
                "student_id": self.student.id,
                "construct_id": self.construct.id,
                "date": "2026-09-30",
            }
        )
        Evidence = self.env["school_character_observation.evidence"]
        full = Evidence.create(
            {
                "observation_id": observation.id,
                "date": "2026-08-15",
                "indicator_id": self.indicator.id,
            }
        )
        bare = Evidence.create({"observation_id": observation.id, "date": "2026-08-16"})

        self.assertEqual(
            full.name_get()[0][1],
            "%s - %s (2026-08-15)" % (observation.name, self.indicator.name),
        )
        self.assertEqual(bare.name_get()[0][1], "%s (2026-08-16)" % observation.name)
        found = [res[0] for res in Evidence.name_search(self.indicator.name)]
        self.assertIn(full.id, found)
        self.assertNotIn(bare.id, found)

    def test_rating_name_get_and_name_search(self):
        """Check the rating display name and searching by teacher.

        Pure Python -- trigger P1 (L-01: the return value of ``name_get``
        and ``name_search`` cannot be asserted from YAML).
        """
        scale = self.env["school_character_scale"].create(
            {"name": "Name Scale", "code": "NAME-SCL"}
        )
        level = self.env["school_character_level"].create(
            {
                "name": "Name Level",
                "code": "NAME-LVL",
                "scale_id": scale.id,
                "sequence": 10,
            }
        )
        anchor = self.env["school_character_anchor"].create(
            {
                "name": "Name Anchor",
                "code": "NAME-ANC",
                "construct_id": self.construct.id,
                "level_id": level.id,
                "source_type": "observation",
                "sample_text": "Reports own mistake.",
            }
        )
        employee = self.env["hr.employee"].create({"name": "Name Employee"})
        teacher = self.env["school_teacher"].create(
            {
                "name": "Name Rating Teacher",
                "code": "NAME-TCH",
                "employee_id": employee.id,
            }
        )
        calibration = self.env["school_character_calibration"].create(
            {"date": "2026-07-20"}
        )
        Rating = self.env["school_character_calibration.rating"]
        full = Rating.create(
            {
                "calibration_id": calibration.id,
                "participant_id": teacher.id,
                "anchor_id": anchor.id,
            }
        )
        bare = Rating.create({"calibration_id": calibration.id})

        self.assertEqual(
            full.name_get()[0][1],
            "%s - %s - %s" % (calibration.name, teacher.name, anchor.name),
        )
        self.assertEqual(bare.name_get()[0][1], calibration.name)
        found = [res[0] for res in Rating.name_search(teacher.name)]
        self.assertIn(full.id, found)
        self.assertNotIn(bare.id, found)
