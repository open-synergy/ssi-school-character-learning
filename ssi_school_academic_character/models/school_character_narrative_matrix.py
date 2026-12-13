# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models


class SchoolCharacterNarrativeMatrix(models.Model):
    """Lays out the character narratives of a homeroom as a matrix.

    A read-only SQL view with one row per student of a homeroom and per
    active character narrative period of the academic year of that
    homeroom, whether or not the student has a narrative in the period.
    The rows are dense, so every student has a cell in every period and
    the matrix widget builds the same columns for all students. The
    text of the cell is the narrative of the student in the period.
    """

    _name = "school_character_narrative_matrix"
    _description = "Character Narrative Matrix"
    _auto = False
    _order = "date_start, period_id, student_label, enrollment_id"
    _rec_name = "student_label"
    # Models the view reads from, flushed before the view is searched.
    _depends = {
        "school_enrollment": ["homeroom_id", "student_id", "state"],
        "school_homeroom": ["school_id", "academic_year_id"],
        "school_character_narrative_period": [
            "school_id",
            "academic_year_id",
            "date_start",
            "active",
        ],
        "school_character_narrative": [
            "homeroom_id",
            "period_id",
            "state",
        ],
        "school_character_narrative.line": [
            "narrative_id",
            "enrollment_id",
        ],
        "school_student": ["contact_id", "code", "name"],
        "res.partner": ["nickname"],
    }

    homeroom_id = fields.Many2one(
        string="Homeroom",
        comodel_name="school_homeroom",
        readonly=True,
        help="Homeroom the student is enrolled in.",
    )
    enrollment_id = fields.Many2one(
        string="Enrollment",
        comodel_name="school_enrollment",
        readonly=True,
        help="Enrollment of the student in the homeroom.",
    )
    student_id = fields.Many2one(
        string="Student",
        comodel_name="school_student",
        readonly=True,
        help="Student of the enrollment.",
    )
    student_label = fields.Char(
        string="Student Label",
        readonly=True,
        help="Nickname of the student, or the name when there is none, "
        "followed by the code of the student. The code keeps two "
        "students with the same nickname on separate rows.",
    )
    period_id = fields.Many2one(
        string="Period",
        comodel_name="school_character_narrative_period",
        readonly=True,
        help="Character narrative period of the column.",
    )
    date_start = fields.Date(
        string="Start Date",
        readonly=True,
        help="First day of the period. It orders the columns.",
    )
    narrative_id = fields.Many2one(
        string="# Narrative",
        comodel_name="school_character_narrative",
        readonly=True,
        help="Character narrative of the homeroom in the period. "
        "Empty when the homeroom has no narrative in the period.",
    )
    line_id = fields.Many2one(
        string="Narrative Line",
        comodel_name="school_character_narrative.line",
        readonly=True,
        help="Line of the student in the narrative. Empty when the "
        "student has no line in the period.",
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
        help="State of the narrative of the period.",
    )
    cell_text = fields.Text(
        string="Narrative Text",
        compute="_compute_cell_text",
        store=False,
        compute_sudo=False,
        readonly=True,
        help="Text of the cell. Empty when the student has no line in "
        "the period. A narrative that is not done shows a draft mark "
        "only. A done narrative shows the context (K), observed "
        "behavior (P), interpretation (I) and next step (L), each on "
        "its own line, without the parts that are empty.",
    )

    @api.depends(
        "line_id",
        "state",
        "line_id.context",
        "line_id.observed_behavior",
        "line_id.interpretation",
        "line_id.next_step",
    )
    def _compute_cell_text(self):
        """Compute the text of the cell from the narrative line.

        The record rules of the view equal the ones of the narrative
        line, so the line is read without elevated rights.
        """
        for record in self:
            result = False
            line = record.line_id
            if line and record.state != "done":
                result = _("(Draft…)")
            elif line:
                parts = []
                for label, value in (
                    ("K", line.context),
                    ("P", line.observed_behavior),
                    ("I", line.interpretation),
                    ("L", line.next_step),
                ):
                    if value:
                        parts.append("%s: %s" % (label, value))
                result = "\n".join(parts) or False
            record.cell_text = result

    @property
    def _table_query(self):
        """Return the SQL query that backs this view model.

        :return: SQL string selecting one row per enrollment and period
        """
        return "%s %s" % (self._select(), self._from())

    @api.model
    def _select(self):
        """Return the SELECT clause of the matrix view.

        The ``id`` is a running number over the sort key of the model,
        so it is only meant for the rows of the view and nothing else
        refers to it.

        :return: SQL fragment selecting the columns of the matrix
        """
        select_str = """
        SELECT
            ROW_NUMBER() OVER (
                ORDER BY
                    p.date_start,
                    p.id,
                    COALESCE(NULLIF(c.nickname, ''), s.name, '')
                        || ' [' || COALESCE(s.code, '') || ']',
                    e.id
            ) AS id,
            h.id AS homeroom_id,
            e.id AS enrollment_id,
            e.student_id AS student_id,
            COALESCE(NULLIF(c.nickname, ''), s.name, '')
                || ' [' || COALESCE(s.code, '') || ']' AS student_label,
            p.id AS period_id,
            p.date_start AS date_start,
            n.id AS narrative_id,
            l.id AS line_id,
            n.state AS state
        """
        return select_str

    @api.model
    def _from(self):
        """Return the FROM clause of the matrix view.

        :return: SQL fragment joining the enrollments of a homeroom
            with the active periods of the academic year of the
            homeroom, and then with the narrative and the line when
            they exist. An enrollment is kept when it is open or done,
            or when it has a line in a narrative that is not cancelled.
        """
        from_str = """
        FROM school_enrollment e
        JOIN school_homeroom h ON h.id = e.homeroom_id
        JOIN school_character_narrative_period p
            ON p.school_id = h.school_id
            AND p.academic_year_id = h.academic_year_id
            AND p.active
        LEFT JOIN school_character_narrative n
            ON n.homeroom_id = h.id
            AND n.period_id = p.id
            AND n.state != 'cancel'
        LEFT JOIN school_character_narrative_line l
            ON l.narrative_id = n.id
            AND l.enrollment_id = e.id
        LEFT JOIN school_student s ON s.id = e.student_id
        LEFT JOIN res_partner c ON c.id = s.contact_id
        WHERE e.state IN ('open', 'done') OR l.id IS NOT NULL
        """
        return from_str
