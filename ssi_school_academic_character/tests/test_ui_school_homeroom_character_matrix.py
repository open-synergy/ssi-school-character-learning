# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0, HttpCase does not set up
# cls.env in setUpClass, so fixtures written there would fail with
# AttributeError before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiSchoolHomeroomCharacterMatrix(HttpSavepointCase):
    """Tour test of the character narrative matrix of a homeroom."""

    @classmethod
    def _advance(cls, record):
        """Confirm and approve a record through its workflow actions.

        :param record: the record to open
        :return: nothing
        :raises AssertionError: when the record is not ``open`` once
            the workflow actions have run
        """
        record = record.with_user(cls.admin)
        record.action_confirm()
        record.invalidate_cache()
        record.action_approve_approval()
        record.invalidate_cache()
        if record.state != "open":
            raise AssertionError(
                "Fixture %s id %s is in state %r after confirm and "
                "approve, expected 'open'." % (record._name, record.id, record.state)
            )

    @classmethod
    def setUpClass(cls):
        """Create an open homeroom with one student and two periods.

        The period P2 is created before P1, so the order of the ids is
        not the chronological order. ``user_id`` is explicit on every
        document: ``cls.env`` runs as SUPERUSER, and the internal-user
        record rule would otherwise hide these fixtures from the
        tour's admin session. Every code is explicit and unique.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        grade_type = cls.env["school_grade_type"].create(
            {"name": "TOUR SHM Grade Type", "code": "TOUR-SHM-GT"}
        )
        school = cls.env["school"].create(
            {
                "name": "TOUR SHM School",
                "code": "TOUR-SHM-SC",
                "grade_type_id": grade_type.id,
            }
        )
        year = cls.env["school_academic_year"].create(
            {
                "name": "TOUR SHM Year",
                "code": "TOUR-SHM-AY",
                "date_start": "2026-01-01",
                "date_end": "2027-12-31",
            }
        )
        term = cls.env["school_academic_term"].create(
            {
                "name": "TOUR SHM Term",
                "code": "TOUR-SHM-TM",
                "date_start": "2026-01-01",
                "date_end": "2027-12-31",
                "year_id": year.id,
                "enrollment_state": "open",
            }
        )
        grade = cls.env["school_grade"].create(
            {"name": "TOUR SHM Grade", "code": "TOUR-SHM-GR", "type_id": grade_type.id}
        )
        grade_class = cls.env["school_grade_class"].create(
            {
                "name": "TOUR SHM Class",
                "code": "TOUR-SHM-CL",
                "school_id": school.id,
                "grade_id": grade.id,
            }
        )
        partner = cls.env["res.partner"].create({"name": "TOUR SHM Teacher Address"})
        employee = cls.env["hr.employee"].create(
            {
                "name": "TOUR SHM Teacher Employee",
                "company_id": cls.env.ref("base.main_company").id,
                "address_home_id": partner.id,
            }
        )
        teacher = cls.env["school_teacher"].create(
            {
                "name": "TOUR SHM Teacher",
                "code": "TOUR-SHM-TE",
                "employee_id": employee.id,
            }
        )
        # The number is assigned by hand so the tour can pick the row
        # by predictable text; it is kept when the homeroom opens.
        homeroom = cls.env["school_homeroom"].create(
            {
                "name": "TOUR-SHM-HR-001",
                "academic_year_id": year.id,
                "academic_term_id": term.id,
                "school_id": school.id,
                "grade_id": grade.id,
                "grade_class_id": grade_class.id,
                "teacher_id": teacher.id,
            }
        )
        cls._advance(homeroom)
        contact = cls.env["res.partner"].create(
            {"name": "TOUR SHM Student", "nickname": "Bani"}
        )
        student = cls.env["school_student"].create(
            {
                "name": "TOUR SHM Student",
                "code": "TOUR-SHM-ST",
                "contact_id": contact.id,
                "school_id": school.id,
            }
        )
        enrollment = cls.env["school_enrollment"].create(
            {
                "academic_year_id": year.id,
                "academic_term_id": term.id,
                "school_id": school.id,
                "grade_id": grade.id,
                "grade_class_id": grade_class.id,
                "homeroom_id": homeroom.id,
                "student_id": student.id,
                "currency_id": cls.env.company.currency_id.id,
            }
        )
        cls._advance(enrollment)
        for name, code, date_start, date_end in (
            ("TOUR SHM P2", "TOUR-SHM-P2", "2026-09-01", "2026-09-30"),
            ("TOUR SHM P1", "TOUR-SHM-P1", "2026-08-01", "2026-08-31"),
        ):
            cls.env["school_character_narrative_period"].create(
                {
                    "name": name,
                    "code": code,
                    "school_id": school.id,
                    "academic_year_id": year.id,
                    "date_start": date_start,
                    "date_end": date_end,
                }
            )

    def test_view_character_narrative_matrix(self):
        """Open the character narrative matrix from the homeroom.

        IK: docs/school_homeroom/19-view-character-narrative-matrix.md
        """
        self.start_tour(
            "/web",
            "ssi_school_academic_character_school_homeroom_view_character_narrative_matrix",
            login="admin",
        )
