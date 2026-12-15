# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
"""Deviation from the odoo-yaml-test standard (P8, L-01, L-19).

The character narrative report is rendered and its HTML is read back
as text, which YAML cannot express because ``action: call`` drops the
return value of a method (L-01) and the rendered report cannot be read
as a record (L-19).

CI runs on Python 3.6 -- no walrus operator.
"""
from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged

REPORT = "ssi_school_academic_character.report_school_character_narrative_pdf"


@tagged("post_install", "-at_install")
class TestSchoolCharacterNarrativeReport(YamlTransactionCase):
    """Cover the PDF report of ``school_character_narrative``.

    The scenario renders the report of a narrative and reads back its
    HTML.
    """

    def setUp(self):
        """Create a draft narrative with one line.

        :return: nothing
        """
        super().setUp()
        env = self.env
        count = env["school"].search_count([])
        grade_type = env["school_grade_type"].create(
            {"name": "SCR Grade Type", "code": "SCRGT%d" % count}
        )
        school = env["school"].create(
            {
                "name": "SCR School",
                "code": "SCRSC%d" % count,
                "grade_type_id": grade_type.id,
            }
        )
        year = env["school_academic_year"].create(
            {
                "name": "SCR Academic Year",
                "code": "SCRAY%d" % count,
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        term = env["school_academic_term"].create(
            {
                "name": "SCR Term",
                "code": "SCRTM%d" % count,
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "year_id": year.id,
                "enrollment_state": "open",
            }
        )
        grade = env["school_grade"].create(
            {
                "name": "SCR Grade",
                "code": "SCRGR%d" % count,
                "type_id": grade_type.id,
            }
        )
        grade_class = env["school_grade_class"].create(
            {
                "name": "SCR Class",
                "code": "SCRCL%d" % count,
                "school_id": school.id,
                "grade_id": grade.id,
            }
        )
        employee = env["hr.employee"].create({"name": "SCR Teacher Employee"})
        teacher = env["school_teacher"].create(
            {
                "name": "SCR Teacher",
                "code": "SCRTC%d" % count,
                "employee_id": employee.id,
            }
        )
        homeroom = env["school_homeroom"].create(
            {
                "teacher_id": teacher.id,
                "academic_year_id": year.id,
                "academic_term_id": term.id,
                "school_id": school.id,
                "grade_id": grade.id,
                "grade_class_id": grade_class.id,
            }
        )
        contact = env["res.partner"].create({"name": "SCR Contact"})
        student = env["school_student"].create(
            {
                "name": "SCR Student",
                "code": "SCRST%d" % count,
                "contact_id": contact.id,
                "school_id": school.id,
            }
        )
        enrollment = env["school_enrollment"].create(
            {
                "academic_year_id": year.id,
                "academic_term_id": term.id,
                "school_id": school.id,
                "grade_id": grade.id,
                "grade_class_id": grade_class.id,
                "homeroom_id": homeroom.id,
                "student_id": student.id,
                "currency_id": env.company.currency_id.id,
            }
        )
        period = env["school_character_narrative_period"].create(
            {
                "name": "SCR Period",
                "code": "SCRPD%d" % count,
                "school_id": school.id,
                "academic_year_id": year.id,
                "date_start": "2026-08-01",
                "date_end": "2026-08-31",
            }
        )
        self.narrative = env["school_character_narrative"].create(
            {
                "homeroom_id": homeroom.id,
                "period_id": period.id,
                "user_id": env.ref("base.user_admin").id,
                "line_ids": [
                    (
                        0,
                        0,
                        {
                            "enrollment_id": enrollment.id,
                            "context": "SCR context text",
                            "observed_behavior": "SCR behavior text",
                        },
                    )
                ],
            }
        )

    def test_narrative_report_html(self):
        """Render the narrative report and read back its HTML (P8, L-01).

        The HTML carries the context of the line, its narrative and the
        student name.
        """
        report = self.env["ir.actions.report"]._get_report_from_name(REPORT)
        html = report._render_qweb_html(self.narrative.ids)[0].decode("utf-8")
        self.assertIn("Character Narrative", html)
        self.assertIn("SCR context text", html)
        self.assertIn("SCR context text SCR behavior text", html)
        self.assertIn("SCR Student", html)

    def test_narrative_report_pdf_body(self):
        """Prepare the report HTML as the PDF render does (P8, L-01).

        ``_render_qweb_pdf`` falls back to HTML in a test, so the
        HTML of two narratives is read back and split into the body
        the PDF engine receives.
        """
        env = self.env
        first_period = self.narrative.period_id
        next_period = env["school_character_narrative_period"].create(
            {
                "name": "SCR Next Period",
                "code": "SCRNP%d" % first_period.id,
                "school_id": first_period.school_id.id,
                "academic_year_id": first_period.academic_year_id.id,
                "date_start": "2026-09-01",
                "date_end": "2026-09-30",
            }
        )
        second = env["school_character_narrative"].create(
            {
                "homeroom_id": self.narrative.homeroom_id.id,
                "period_id": next_period.id,
                "user_id": env.ref("base.user_admin").id,
            }
        )
        report = env["ir.actions.report"]._get_report_from_name(REPORT)
        html = report._render_qweb_html([self.narrative.id, second.id])[0]
        html = html.decode("utf-8")
        self.assertIn("<main", html)
        bodies = report._prepare_html(html)[0]
        self.assertEqual(len(bodies), 2)
        self.assertIn("SCR Student", bodies[0].decode("utf-8"))
