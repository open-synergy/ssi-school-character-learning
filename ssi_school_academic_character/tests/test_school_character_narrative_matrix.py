# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
"""Deviation from the odoo-yaml-test standard (P1, L-01, P3, L-06).

The action that opens the matrix returns a window action dict, which
``action: call`` drops (L-01), and the order of the rows of the
one2many cannot be asserted row by row in YAML (L-06).

CI runs on Python 3.6 -- no walrus operator.
"""
from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolCharacterNarrativeMatrix(YamlTransactionCase):
    """Cover the character narrative matrix of ``school_homeroom``.

    The YAML scenario covers the cells and the access, the Python
    methods cover the order of the rows and the window action.
    """

    def setUp(self):
        """Create a homeroom of two students and three periods.

        The periods are created in the reverse order of their dates,
        so the order of their ids is not the chronological order.

        :return: nothing
        """
        super().setUp()
        env = self.env
        count = env["school"].search_count([])
        grade_type = env["school_grade_type"].create(
            {"name": "SMP Grade Type", "code": "SMPGT%d" % count}
        )
        school = env["school"].create(
            {
                "name": "SMP School",
                "code": "SMPSC%d" % count,
                "grade_type_id": grade_type.id,
            }
        )
        year = env["school_academic_year"].create(
            {
                "name": "SMP Academic Year",
                "code": "SMPAY%d" % count,
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        term = env["school_academic_term"].create(
            {
                "name": "SMP Term",
                "code": "SMPTM%d" % count,
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "year_id": year.id,
                "enrollment_state": "open",
            }
        )
        grade = env["school_grade"].create(
            {
                "name": "SMP Grade",
                "code": "SMPGR%d" % count,
                "type_id": grade_type.id,
            }
        )
        grade_class = env["school_grade_class"].create(
            {
                "name": "SMP Class",
                "code": "SMPCL%d" % count,
                "school_id": school.id,
                "grade_id": grade.id,
            }
        )
        employee = env["hr.employee"].create({"name": "SMP Teacher Employee"})
        teacher = env["school_teacher"].create(
            {
                "name": "SMP Teacher",
                "code": "SMPTE%d" % count,
                "employee_id": employee.id,
            }
        )
        self.homeroom = env["school_homeroom"].create(
            {
                "academic_year_id": year.id,
                "academic_term_id": term.id,
                "school_id": school.id,
                "grade_id": grade.id,
                "grade_class_id": grade_class.id,
                "teacher_id": teacher.id,
            }
        )
        for suffix in ("A", "B"):
            contact = env["res.partner"].create({"name": "SMP Student %s" % suffix})
            student = env["school_student"].create(
                {
                    "name": "SMP Student %s" % suffix,
                    "code": "SMPST%s%d" % (suffix, count),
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
                    "homeroom_id": self.homeroom.id,
                    "student_id": student.id,
                    "currency_id": env.company.currency_id.id,
                }
            )
            # OdooBot (uid 1) is not an approver; the admin user is.
            admin = env.ref("base.user_admin")
            enrollment.with_user(admin).action_confirm()
            enrollment.invalidate_cache()
            enrollment.with_user(admin).action_approve_approval()
            enrollment.invalidate_cache()
            self.assertEqual(enrollment.state, "open")
        self.periods = {}
        for name, date_start, date_end in (
            ("P3", "2026-10-01", "2026-10-31"),
            ("P1", "2026-08-01", "2026-08-31"),
            ("P2", "2026-09-01", "2026-09-30"),
        ):
            self.periods[name] = env["school_character_narrative_period"].create(
                {
                    "name": "SMP %s" % name,
                    "code": "SMP%s%d" % (name, count),
                    "school_id": school.id,
                    "academic_year_id": year.id,
                    "date_start": date_start,
                    "date_end": date_end,
                }
            )

    def test_school_character_narrative_matrix(self):
        """Run the cells and access scenarios of the matrix."""
        self.run_yaml_scenario("test_school_character_narrative_matrix.yaml")

    def test_matrix_rows_are_in_chronological_order(self):
        """Read the rows of the matrix in the order of the columns.

        Pure Python -- trigger P3 (L-06: YAML cannot assert the order
        of the rows). Every period holds all students in the same
        order, and the periods follow their start date although their
        ids do not.
        """
        rows = self.homeroom.character_narrative_matrix_ids
        self.assertEqual(len(rows), 6)
        expected = [
            self.periods["P1"],
            self.periods["P1"],
            self.periods["P2"],
            self.periods["P2"],
            self.periods["P3"],
            self.periods["P3"],
        ]
        self.assertEqual([r.period_id.id for r in rows], [p.id for p in expected])
        labels = rows.mapped("student_label")
        self.assertEqual(labels[0:2], labels[2:4])
        self.assertEqual(labels[0:2], labels[4:6])

    def test_action_view_character_narrative_matrix(self):
        """Assert the window action that opens the matrix.

        Pure Python -- trigger P1 (L-01: ``action: call`` discards the
        return value). The action shows the homeroom in the form of
        the matrix.
        """
        action = self.homeroom.action_view_character_narrative_matrix()
        view = self.env.ref(
            "ssi_school_academic_character."
            "school_homeroom_character_narrative_matrix_view_form"
        )
        self.assertEqual(action["res_model"], "school_homeroom")
        self.assertEqual(action["res_id"], self.homeroom.id)
        self.assertEqual(action["views"], [(view.id, "form")])
