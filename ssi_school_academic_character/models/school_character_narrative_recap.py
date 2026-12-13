# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class SchoolCharacterNarrativeRecap(models.Model):
    """Summarises the character narratives per student and period.

    A read-only SQL view with one row per line of a character narrative
    that is not cancelled, so one row per student and period. Each row
    holds the state of the narrative and the review result of the
    validator. The view is always computed from the current tables, so
    it needs no recomputation. It is read as a list grouped by period
    and as a pivot of students against periods.
    """

    _name = "school_character_narrative_recap"
    _description = "Character Narrative Recap"
    _auto = False
    _order = "date_start desc, homeroom_id, student_id"
    _rec_name = "student_id"
    # Models the view reads from, flushed before the view is searched.
    _depends = {
        "school_character_narrative": [
            "period_id",
            "school_id",
            "academic_year_id",
            "date_start",
            "homeroom_id",
            "grade_class_id",
            "state",
        ],
        "school_character_narrative.line": [
            "narrative_id",
            "student_id",
            "review_result",
        ],
        "school_student": ["contact_id"],
        "res.partner": ["nickname"],
    }

    narrative_id = fields.Many2one(
        string="# Narrative",
        comodel_name="school_character_narrative",
        readonly=True,
        help="Character narrative the row belongs to.",
    )
    period_id = fields.Many2one(
        string="Period",
        comodel_name="school_character_narrative_period",
        readonly=True,
        help="Period of the narrative.",
    )
    school_id = fields.Many2one(
        string="School",
        comodel_name="school",
        readonly=True,
        help="School of the narrative.",
    )
    academic_year_id = fields.Many2one(
        string="Academic Year",
        comodel_name="school_academic_year",
        readonly=True,
        help="Academic year of the narrative.",
    )
    date_start = fields.Date(
        string="Start Date",
        readonly=True,
        help="First day of the period of the narrative.",
    )
    homeroom_id = fields.Many2one(
        string="Homeroom",
        comodel_name="school_homeroom",
        readonly=True,
        help="Homeroom of the narrative.",
    )
    grade_class_id = fields.Many2one(
        string="Grade Class",
        comodel_name="school_grade_class",
        readonly=True,
        help="Grade class of the homeroom.",
    )
    student_id = fields.Many2one(
        string="Student",
        comodel_name="school_student",
        readonly=True,
        help="Student of the line.",
    )
    nickname = fields.Char(
        string="Nickname",
        readonly=True,
        help="Nickname of the contact of the student.",
    )
    state = fields.Selection(
        string="State",
        selection=[
            ("draft", "Draft"),
            ("confirm", "Waiting for Approval"),
            ("reject", "Rejected"),
            ("done", "Done"),
            ("cancel", "Cancelled"),
        ],
        readonly=True,
        help="State of the narrative.",
    )
    review_result = fields.Selection(
        string="Review Result",
        selection=[
            ("appropriate", "Appropriate"),
            ("needs_revision", "Needs Revision"),
        ],
        readonly=True,
        help="Review result the validator gave the student. Empty "
        "until it is filled.",
    )

    @property
    def _table_query(self):
        """Return the SQL query that backs this view model.

        :return: SQL string selecting one row per narrative line
        """
        return "%s %s" % (self._select(), self._from())

    @api.model
    def _select(self):
        """Return the SELECT clause of the recap view.

        :return: SQL fragment selecting the columns of the recap
        """
        select_str = """
        SELECT
            l.id AS id,
            n.id AS narrative_id,
            n.period_id AS period_id,
            n.school_id AS school_id,
            n.academic_year_id AS academic_year_id,
            n.date_start AS date_start,
            n.homeroom_id AS homeroom_id,
            n.grade_class_id AS grade_class_id,
            l.student_id AS student_id,
            p.nickname AS nickname,
            n.state AS state,
            l.review_result AS review_result
        """
        return select_str

    @api.model
    def _from(self):
        """Return the FROM clause of the recap view.

        :return: SQL fragment joining the lines, their narrative and
            the contact of the student, without cancelled narratives
        """
        from_str = """
        FROM school_character_narrative_line l
        JOIN school_character_narrative n ON n.id = l.narrative_id
        LEFT JOIN school_student s ON s.id = l.student_id
        LEFT JOIN res_partner p ON p.id = s.contact_id
        WHERE n.state != 'cancel'
        """
        return from_str
