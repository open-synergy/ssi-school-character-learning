# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0, HttpCase does not set up
# cls.env in setUpClass, so fixtures written there would fail with
# AttributeError before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiSchoolAcademicCharacter(HttpSavepointCase):
    """Tour tests for the ``ssi_school_academic_character`` instructions."""

    @classmethod
    def _create_student(cls, name):
        """Create a student with its contact.

        :param name: name of the student
        :return: the new ``school_student`` record
        """
        contact = cls.env["res.partner"].create({"name": name})
        return cls.env["school_student"].create(
            {
                "name": name,
                "code": "/",
                "contact_id": contact.id,
                "school_id": cls.school.id,
            }
        )

    @classmethod
    def _create_open_enrollment(cls, student):
        """Create the enrollment of a student and open it.

        :param student: the ``school_student`` to enroll
        :return: the opened ``school_enrollment`` record
        :raises AssertionError: when the enrollment is not ``open``
        """
        enrollment = cls.env["school_enrollment"].create(
            {
                "academic_year_id": cls.year.id,
                "academic_term_id": cls.term.id,
                "school_id": cls.school.id,
                "grade_id": cls.grade.id,
                "grade_class_id": cls.grade_class.id,
                "homeroom_id": cls.homeroom.id,
                "student_id": student.id,
                "currency_id": cls.env.company.currency_id.id,
            }
        )
        enrollment = enrollment.with_user(cls.admin)
        enrollment.action_confirm()
        enrollment.invalidate_cache()
        enrollment.action_approve_approval()
        enrollment.invalidate_cache()
        if enrollment.state != "open":
            raise AssertionError(
                "Fixture %s id %s is in state %r after confirm and "
                "approve, expected 'open'."
                % (enrollment._name, enrollment.id, enrollment.state)
            )
        return enrollment

    @classmethod
    def setUpClass(cls):
        """Create the master data and the fixtures of both tours.

        ``user_id`` is explicit on every record: ``cls.env`` runs as
        SUPERUSER, and the internal-user record rule would otherwise
        hide these fixtures from the tour's admin session.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        grade_type = cls.env["school_grade_type"].create(
            {"name": "TOUR SAC Grade Type", "code": "/"}
        )
        cls.school = cls.env["school"].create(
            {"name": "TOUR SAC School", "code": "/", "grade_type_id": grade_type.id}
        )
        cls.year = cls.env["school_academic_year"].create(
            {
                "name": "TOUR SAC Year",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        cls.term = cls.env["school_academic_term"].create(
            {
                "name": "TOUR SAC Term",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "year_id": cls.year.id,
                "enrollment_state": "open",
            }
        )
        cls.grade = cls.env["school_grade"].create(
            {"name": "TOUR SAC Grade", "code": "/", "type_id": grade_type.id}
        )
        cls.grade_class = cls.env["school_grade_class"].create(
            {
                "name": "TOUR SAC Class",
                "code": "/",
                "school_id": cls.school.id,
                "grade_id": cls.grade.id,
            }
        )
        partner = cls.env["res.partner"].create({"name": "TOUR SAC Teacher Address"})
        employee = cls.env["hr.employee"].create(
            {
                "name": "TOUR SAC Teacher Employee",
                "company_id": cls.env.ref("base.main_company").id,
                "address_home_id": partner.id,
            }
        )
        cls.teacher = cls.env["school_teacher"].create(
            {"name": "TOUR SAC Teacher", "code": "/", "employee_id": employee.id}
        )
        cls.homeroom = cls.env["school_homeroom"].create(
            {
                "academic_year_id": cls.year.id,
                "academic_term_id": cls.term.id,
                "school_id": cls.school.id,
                "grade_id": cls.grade.id,
                "grade_class_id": cls.grade_class.id,
                "teacher_id": cls.teacher.id,
            }
        )
        profile = cls.env["school_character_profile"].create(
            {"name": "TOUR SAC Profile", "code": "/"}
        )
        construct = cls.env["school_character_construct"].create(
            {
                "name": "TOUR SAC Construct",
                "code": "TOUR-SAC-CON",
                "profile_id": profile.id,
            }
        )
        cls.env["school_character_indicator"].create(
            {
                "name": "TOUR SAC Indicator",
                "code": "TOUR-SAC-IND",
                "construct_id": construct.id,
                "indicator_type": "positive",
            }
        )

        # -- Review tour: a Draft report card whose type shows the
        # character section, with a growth report of the same student.
        review_student = cls._create_student("TOUR SAC Student REVIEW")
        review_enrollment = cls._create_open_enrollment(review_student)
        growth = cls.env["school_character_growth_report"].create(
            {
                "student_id": review_student.id,
                "academic_year_id": cls.year.id,
                "academic_term_id": cls.term.id,
                "user_id": cls.admin.id,
            }
        )
        cls.env["school_character_growth_report.line"].create(
            {
                "report_id": growth.id,
                "construct_id": construct.id,
                "narrative": "TOUR SAC Growth Narrative",
            }
        )
        report_type = cls.env["school_report_card_type"].create(
            {
                "name": "TOUR SAC Report Card Type",
                "code": "/",
                "term_type": "mid_term",
                "assessment_mode": "narrative",
                "show_character_section": True,
            }
        )
        cls.env["school_report_card"].create(
            {
                "enrollment_id": review_enrollment.id,
                "type_id": report_type.id,
                "print_date": "2026-12-20",
                "user_id": cls.admin.id,
            }
        )

        # -- Tag tour: a Draft journal with one line for a student.
        tag_student = cls._create_student("TOUR SAC Student TAG")
        tag_enrollment = cls._create_open_enrollment(tag_student)
        journal = cls.env["school_assessment_journal"].create(
            {
                "homeroom_id": cls.homeroom.id,
                "topic": "TOUR SAC TAG",
                "date_start": "2026-12-07",
                "date_end": "2026-12-11",
                "user_id": cls.admin.id,
            }
        )
        cls.env["school_assessment_journal_line"].create(
            {
                "journal_id": journal.id,
                "enrollment_id": tag_enrollment.id,
                "date": "2026-12-08",
                "note": "TOUR SAC note",
            }
        )

    def test_review_character_section(self):
        """The Character tab lists the narrative of the linked report.

        IK: docs/school_report_card/12-review-character-section.md
        """
        self.start_tour(
            "/web",
            "ssi_school_academic_character_school_report_card_review_character_section",
            login="admin",
        )

    def test_tag_character_indicators(self):
        """A journal line can be tagged with a character indicator.

        IK: docs/school_assessment_journal/07-tag-character-indicators.md
        """
        self.start_tour(
            "/web",
            "ssi_school_academic_character_school_assessment_journal_tag_character_indicators",
            login="admin",
        )
