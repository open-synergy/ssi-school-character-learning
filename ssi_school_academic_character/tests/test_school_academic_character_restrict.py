# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase
from psycopg2 import IntegrityError

from odoo.tests import tagged
from odoo.tools import mute_logger


@tagged("post_install", "-at_install")
class TestSchoolAcademicCharacterRestrict(YamlTransactionCase):
    """Check the narrative line name and the indicator delete restriction."""

    def setUp(self):
        """Build the homeroom, the student and the indicator fixtures."""
        super().setUp()
        grade_type = self.env["school_grade_type"].create(
            {"name": "SCD Grade Type", "code": "SCDGT"}
        )
        school = self.env["school"].create(
            {"name": "SCD School", "code": "SCDSC", "grade_type_id": grade_type.id}
        )
        year = self.env["school_academic_year"].create(
            {
                "name": "SCD Academic Year",
                "code": "SCDAY",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        term = self.env["school_academic_term"].create(
            {
                "name": "SCD Term",
                "code": "SCDTM",
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "year_id": year.id,
                "enrollment_state": "open",
            }
        )
        grade = self.env["school_grade"].create(
            {"name": "SCD Grade", "code": "SCDGR", "type_id": grade_type.id}
        )
        grade_class = self.env["school_grade_class"].create(
            {
                "name": "SCD Class",
                "code": "SCDCL",
                "school_id": school.id,
                "grade_id": grade.id,
            }
        )
        employee = self.env["hr.employee"].create({"name": "SCD Teacher Employee"})
        teacher = self.env["school_teacher"].create(
            {"name": "SCD Teacher", "code": "SCDTC", "employee_id": employee.id}
        )
        self.homeroom = self.env["school_homeroom"].create(
            {
                "academic_year_id": year.id,
                "academic_term_id": term.id,
                "school_id": school.id,
                "grade_id": grade.id,
                "grade_class_id": grade_class.id,
                "teacher_id": teacher.id,
            }
        )
        contact = self.env["res.partner"].create({"name": "SCD Student Contact"})
        student = self.env["school_student"].create(
            {
                "name": "SCD Student",
                "code": "SCDST",
                "contact_id": contact.id,
                "school_id": school.id,
            }
        )
        self.enrollment = self.env["school_enrollment"].create(
            {
                "academic_year_id": year.id,
                "academic_term_id": term.id,
                "school_id": school.id,
                "grade_id": grade.id,
                "grade_class_id": grade_class.id,
                "homeroom_id": self.homeroom.id,
                "student_id": student.id,
                "currency_id": self.env.company.currency_id.id,
            }
        )
        self.period = self.env["school_character_narrative_period"].create(
            {
                "name": "SCD Period",
                "code": "SCDPD",
                "school_id": school.id,
                "academic_year_id": year.id,
                "date_start": "2026-08-01",
                "date_end": "2026-08-31",
            }
        )
        profile = self.env["school_character_profile"].create(
            {"name": "SCD Profile", "code": "SCDPF"}
        )
        construct = self.env["school_character_construct"].create(
            {"name": "SCD Construct", "code": "SCDCO", "profile_id": profile.id}
        )
        self.indicator = self.env["school_character_indicator"].create(
            {
                "name": "SCD Indicator",
                "code": "SCDIN",
                "construct_id": construct.id,
                "indicator_type": "positive",
            }
        )

    def test_narrative_line_display_name_and_search(self):
        """Show a line as narrative and student and find it by both.

        Pure Python - trigger P1 (L-01: YAML discards the return value
        of ``name_get`` and ``name_search``).
        """
        narrative = self.env["school_character_narrative"].create(
            {
                "homeroom_id": self.homeroom.id,
                "period_id": self.period.id,
                "user_id": self.env.ref("base.user_admin").id,
            }
        )
        narrative.write({"name": "SCD/NARRATIVE/0001"})
        line = self.env["school_character_narrative.line"].create(
            {"narrative_id": narrative.id, "enrollment_id": self.enrollment.id}
        )
        self.assertEqual(
            line.name_get(), [(line.id, "SCD/NARRATIVE/0001 - SCD Student")]
        )
        model = self.env["school_character_narrative.line"]
        for text in ("SCD Student", "SCD/NARRATIVE/0001"):
            found = [item[0] for item in model.name_search(text)]
            self.assertIn(line.id, found)
        self.assertEqual(model.name_search("zzz-tak-ada"), [])

    def test_tagged_indicator_cannot_be_deleted(self):
        """Refuse to delete an indicator still tagged on a journal line.

        The evidence of the tag is deleted first, because it already
        restricts the indicator on its own; only the tag remains.

        Pure Python - trigger P5 (L-22: ``psycopg2.IntegrityError`` is
        outside the error types ``expect_error`` understands).
        """
        journal = self.env["school_assessment_journal"].create(
            {
                "homeroom_id": self.homeroom.id,
                "topic": "SCD Topic",
                "date_start": "2026-12-07",
                "date_end": "2026-12-11",
                "user_id": self.env.ref("base.user_admin").id,
            }
        )
        line = self.env["school_assessment_journal_line"].create(
            {
                "journal_id": journal.id,
                "enrollment_id": self.enrollment.id,
                "note_type": "character",
                "date": "2026-12-08",
                "note": "Shared the toys",
                "character_indicator_ids": [(6, 0, self.indicator.ids)],
            }
        )
        self.env["school_character_observation.evidence"].search(
            [("assessment_journal_line_id", "=", line.id)]
        ).unlink()
        with mute_logger("odoo.sql_db"), self.assertRaises(IntegrityError):
            with self.env.cr.savepoint():
                self.indicator.unlink()
        line.invalidate_cache()
        self.assertEqual(line.character_indicator_ids, self.indicator)
