# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0, HttpCase does not set up
# cls.env in setUpClass, so fixtures written there would fail with
# AttributeError before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged

PREFIX = "ssi_school_academic_character_"


@tagged("post_install", "-at_install")
class TestUiSchoolCharacterNarrative(HttpSavepointCase):
    """Tour tests for the character narrative (KAPIL) instructions."""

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
    def _create_period(cls, name, date_start, date_end):
        """Create a period of the school with dates that overlap no other.

        :param name: name of the period
        :param date_start: first day of the period
        :param date_end: last day of the period
        :return: the new ``school_character_narrative_period`` record
        """
        return cls.env["school_character_narrative_period"].create(
            {
                "name": name,
                "code": "/",
                "school_id": cls.school.id,
                "academic_year_id": cls.year.id,
                "date_start": date_start,
                "date_end": date_end,
            }
        )

    @classmethod
    def _create_narrative(cls, suffix, month, with_line=True):
        """Create a draft narrative on its own period.

        :param suffix: scenario name, the period is ``TOUR SCN NP-<suffix>``
        :param month: month of the period, two digits of 2026
        :param with_line: whether to add the line of the student
        :return: the new ``school_character_narrative`` record
        """
        period = cls._create_period(
            "TOUR SCN NP-%s" % suffix,
            "2026-%s-01" % month,
            "2026-%s-28" % month,
        )
        vals = {
            "homeroom_id": cls.homeroom.id,
            "period_id": period.id,
            "user_id": cls.admin.id,
        }
        if with_line:
            vals["line_ids"] = [(0, 0, {"enrollment_id": cls.enrollment.id})]
        return cls.env["school_character_narrative"].create(vals)

    @classmethod
    def _confirm(cls, narrative):
        """Move a narrative to Waiting for Approval through its action.

        :param narrative: the narrative to confirm
        :return: nothing
        :raises AssertionError: when the narrative is not ``confirm``
        """
        narrative = narrative.with_user(cls.admin)
        narrative.action_confirm()
        narrative.invalidate_cache()
        if narrative.state != "confirm":
            raise AssertionError(
                "Fixture %s id %s is in state %r after confirm, "
                "expected 'confirm'." % (narrative._name, narrative.id, narrative.state)
            )

    @classmethod
    def setUpClass(cls):
        """Create the master data and the records required by the tours.

        One open homeroom with one open enrollment is shared by every
        scenario. Every scenario owns a period (``TOUR SCN NP-<name>``)
        and a narrative on it, because a homeroom has one narrative per
        period. ``user_id`` is explicit on every document: ``cls.env``
        runs as SUPERUSER, and the internal-user record rule would
        otherwise hide these fixtures from the tour's admin session.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        grade_type = cls.env["school_grade_type"].create(
            {"name": "TOUR SCN Grade Type", "code": "/"}
        )
        cls.school = cls.env["school"].create(
            {"name": "TOUR SCN School", "code": "/", "grade_type_id": grade_type.id}
        )
        cls.year = cls.env["school_academic_year"].create(
            {
                "name": "TOUR SCN Year",
                "code": "/",
                "date_start": "2026-01-01",
                "date_end": "2027-12-31",
            }
        )
        term = cls.env["school_academic_term"].create(
            {
                "name": "TOUR SCN Term",
                "code": "/",
                "date_start": "2026-01-01",
                "date_end": "2027-12-31",
                "year_id": cls.year.id,
                "enrollment_state": "open",
            }
        )
        grade = cls.env["school_grade"].create(
            {"name": "TOUR SCN Grade", "code": "/", "type_id": grade_type.id}
        )
        grade_class = cls.env["school_grade_class"].create(
            {
                "name": "TOUR SCN Class",
                "code": "/",
                "school_id": cls.school.id,
                "grade_id": grade.id,
            }
        )
        partner = cls.env["res.partner"].create({"name": "TOUR SCN Teacher Address"})
        employee = cls.env["hr.employee"].create(
            {
                "name": "TOUR SCN Teacher Employee",
                "company_id": cls.env.ref("base.main_company").id,
                "address_home_id": partner.id,
            }
        )
        teacher = cls.env["school_teacher"].create(
            {"name": "TOUR SCN Teacher", "code": "/", "employee_id": employee.id}
        )
        # The number is assigned by hand so the tour can pick this record
        # from the Homeroom m2o dropdown by typing predictable text; the
        # number is kept when the homeroom opens.
        cls.homeroom = cls.env["school_homeroom"].create(
            {
                "name": "TOUR-SCN-HR-001",
                "academic_year_id": cls.year.id,
                "academic_term_id": term.id,
                "school_id": cls.school.id,
                "grade_id": grade.id,
                "grade_class_id": grade_class.id,
                "teacher_id": teacher.id,
            }
        )
        cls._advance(cls.homeroom)
        contact = cls.env["res.partner"].create(
            {"name": "TOUR SCN Student", "nickname": "Bani"}
        )
        student = cls.env["school_student"].create(
            {
                "name": "TOUR SCN Student",
                "code": "/",
                "contact_id": contact.id,
                "school_id": cls.school.id,
            }
        )
        cls.enrollment = cls.env["school_enrollment"].create(
            {
                "academic_year_id": cls.year.id,
                "academic_term_id": term.id,
                "school_id": cls.school.id,
                "grade_id": grade.id,
                "grade_class_id": grade_class.id,
                "homeroom_id": cls.homeroom.id,
                "student_id": student.id,
                "currency_id": cls.env.company.currency_id.id,
            }
        )
        cls._advance(cls.enrollment)
        # ``global_use`` makes the reason selectable on every document;
        # without it the wizard radio does not offer the reason.
        cls.env["base.cancel_reason"].create(
            {
                "name": "TOUR SCN Cancel Reason",
                "code": "TOURSCNCR",
                "global_use": True,
            }
        )

        # -- Period tours.
        cls._create_period("TOUR SCN EDIT", "2025-04-01", "2025-04-10")
        cls._create_period("TOUR SCN DELETE", "2025-05-01", "2025-05-31")

        # -- Narrative tours, one narrative on its own period each.
        cls._create_period("TOUR SCN NP-CREATE", "2026-01-01", "2026-01-28")
        cls._create_narrative("GENERATE", "02", with_line=False)
        cls._create_narrative("CONFIRM", "03")
        cls._confirm(cls._create_narrative("APPROVE", "04"))
        cls._confirm(cls._create_narrative("REJECT", "05"))
        cls._create_narrative("CANCEL", "06")
        restart = cls._create_narrative("RESTART", "07")
        cls._confirm(restart)
        restart = restart.with_user(cls.admin)
        restart.action_reject_approval()
        restart.invalidate_cache()
        if restart.state != "reject":
            raise AssertionError(
                "Fixture %s id %s is in state %r after reject, "
                "expected 'reject'." % (restart._name, restart.id, restart.state)
            )
        cls._create_narrative("PRINT", "08")
        cls._create_narrative("RECAP", "09")

        # -- Journal banner tour: the latest period ends before the
        # journal starts, and its line has a next step.
        banner = cls._create_narrative("BANNER", "10")
        banner.line_ids.write({"next_step": "TOUR SCN banner step"})
        cls.env["school_assessment_journal"].create(
            {
                "homeroom_id": cls.homeroom.id,
                "topic": "TOUR SCN BANNER",
                "date_start": "2026-12-07",
                "date_end": "2026-12-11",
                "user_id": cls.admin.id,
            }
        )

    def test_period_create(self):
        """Run the create tour for ``school_character_narrative_period``.

        IK: docs/school_character_narrative_period/01-create.md
        """
        self.start_tour(
            "/web",
            PREFIX + "school_character_narrative_period_create",
            login="admin",
        )

    def test_period_edit(self):
        """Run the edit tour for ``school_character_narrative_period``.

        IK: docs/school_character_narrative_period/02-edit.md
        """
        self.start_tour(
            "/web",
            PREFIX + "school_character_narrative_period_edit",
            login="admin",
        )

    def test_period_delete(self):
        """Run the delete tour for ``school_character_narrative_period``.

        IK: docs/school_character_narrative_period/03-delete.md
        """
        self.start_tour(
            "/web",
            PREFIX + "school_character_narrative_period_delete",
            login="admin",
        )

    def test_narrative_create(self):
        """Run the create tour for ``school_character_narrative``.

        IK: docs/school_character_narrative/01-create.md
        """
        self.start_tour(
            "/web",
            PREFIX + "school_character_narrative_create",
            login="admin",
        )

    def test_narrative_generate_lines(self):
        """Run the generate lines tour for ``school_character_narrative``.

        IK: docs/school_character_narrative/02-generate-lines.md
        """
        self.start_tour(
            "/web",
            PREFIX + "school_character_narrative_generate_lines",
            login="admin",
        )

    def test_narrative_confirm(self):
        """Run the confirm tour for ``school_character_narrative``.

        IK: docs/school_character_narrative/03-confirm.md
        """
        self.start_tour(
            "/web",
            PREFIX + "school_character_narrative_confirm",
            login="admin",
        )

    def test_narrative_review_and_approve(self):
        """Run the review and approve tour for ``school_character_narrative``.

        IK: docs/school_character_narrative/04-review-and-approve.md
        """
        self.start_tour(
            "/web",
            PREFIX + "school_character_narrative_review_and_approve",
            login="admin",
        )

    def test_narrative_reject(self):
        """Run the reject tour for ``school_character_narrative``.

        IK: docs/school_character_narrative/05-reject.md
        """
        self.start_tour(
            "/web",
            PREFIX + "school_character_narrative_reject",
            login="admin",
        )

    def test_narrative_cancel(self):
        """Run the cancel tour for ``school_character_narrative``.

        IK: docs/school_character_narrative/06-cancel.md
        """
        self.start_tour(
            "/web",
            PREFIX + "school_character_narrative_cancel",
            login="admin",
        )

    def test_narrative_restart(self):
        """Run the restart tour for ``school_character_narrative``.

        IK: docs/school_character_narrative/07-restart.md
        """
        self.start_tour(
            "/web",
            PREFIX + "school_character_narrative_restart",
            login="admin",
        )

    def test_narrative_print(self):
        """Run the print tour for ``school_character_narrative``.

        IK: docs/school_character_narrative/08-print.md
        """
        self.start_tour(
            "/web",
            PREFIX + "school_character_narrative_print",
            login="admin",
        )

    def test_recap_view(self):
        """Run the view recap tour for ``school_character_narrative_recap``.

        IK: docs/school_character_narrative_recap/01-view-recap.md
        """
        self.start_tour(
            "/web",
            PREFIX + "school_character_narrative_recap_view_recap",
            login="admin",
        )

    def test_journal_read_previous_narrative_plan(self):
        """Run the banner tour for ``school_assessment_journal``.

        IK: docs/school_assessment_journal/08-read-previous-narrative-plan.md
        """
        self.start_tour(
            "/web",
            PREFIX + "school_assessment_journal_read_previous_narrative_plan",
            login="admin",
        )
