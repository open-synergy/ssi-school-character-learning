# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError
from odoo.osv import expression

REVIEW_FIELDS = [
    "context_review",
    "behavior_review",
    "interpretation_review",
    "next_step_review",
    "review_result",
    "revision_note",
]
DRAFT_ONLY_FIELDS = [
    "narrative_id",
    "enrollment_id",
    "context",
    "observed_behavior",
    "interpretation",
    "next_step",
    "narrative",
]
REVIEW_SELECTION = [
    ("appropriate", "Appropriate"),
    ("needs_revision", "Needs Revision"),
]
VALIDATOR_GROUP = (
    "ssi_school_academic_character.school_character_narrative_validator_group"
)


class SchoolCharacterNarrativeLine(models.Model):
    """Represents the character narrative of one student.

    A line holds an enrollment of the homeroom, the anecdotal notes of
    the journals of the period, the four parts of the narrative -
    Context (K), Observed Behavior (P), Limited Interpretation (I) and
    Next Step (L) - and the narrative that joins them. The review of a
    validator (the Lembar Kritisi) is kept on the same line. The four
    parts can only be changed while the narrative is draft, and the
    review only while it waits for approval, by a validator.
    """

    _name = "school_character_narrative.line"
    _description = "Character Narrative Line"
    _order = "narrative_id, id"

    narrative_id = fields.Many2one(
        string="# Narrative",
        comodel_name="school_character_narrative",
        required=True,
        ondelete="cascade",
        help="Character narrative this line belongs to.",
    )
    narrative_state = fields.Selection(
        string="Narrative State",
        related="narrative_id.state",
        store=False,
        readonly=True,
        help="State of the narrative. It makes the fields of the line "
        "read-only outside the state they are filled in.",
    )
    enrollment_id = fields.Many2one(
        string="Enrollment",
        comodel_name="school_enrollment",
        required=True,
        ondelete="restrict",
        help="Enrollment of the student the line is written for. It "
        "belongs to the homeroom of the narrative.",
    )
    student_id = fields.Many2one(
        string="Student",
        comodel_name="school_student",
        related="enrollment_id.student_id",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="Student of the selected Enrollment.",
    )
    anecdote_summary = fields.Text(
        string="Anecdote Summary",
        readonly=True,
        help="Notes of the student in the assessment journals of the "
        "period, one per row with the date and the note type. It is "
        "refilled each time the narrative lines are generated.",
    )
    objective_matrix_ids = fields.One2many(
        string="Learning Objective Matrix",
        comodel_name="school_character_narrative.line_objective",
        inverse_name="line_id",
        help="Learning objectives and indicators noted for the student "
        "in the period, with the number of occurrences and the trend. "
        "It is replaced each time the narrative lines are generated.",
    )
    context = fields.Text(
        string="Context (K)",
        help="Situation or activity the behavior was seen in.",
    )
    observed_behavior = fields.Text(
        string="Observed Behavior (P)",
        help="What the student did and said, as seen.",
    )
    interpretation = fields.Text(
        string="Limited Interpretation (I)",
        help="Careful reading of the behavior, kept to what was seen.",
    )
    next_step = fields.Text(
        string="Next Step (L)",
        help="What is done next for the student. It is shown on the "
        "journal of the following week of the same homeroom.",
    )
    narrative = fields.Text(
        string="Narrative",
        compute="_compute_narrative",
        store=True,
        readonly=False,
        help="The four parts joined into one paragraph. It follows the "
        "parts each time one of them is changed and can be edited.",
    )
    context_review = fields.Selection(
        string="Context Review",
        selection=REVIEW_SELECTION,
        help="Review of the Context (K) by the validator.",
    )
    behavior_review = fields.Selection(
        string="Behavior Review",
        selection=REVIEW_SELECTION,
        help="Review of the Observed Behavior (P) by the validator.",
    )
    interpretation_review = fields.Selection(
        string="Interpretation Review",
        selection=REVIEW_SELECTION,
        help="Review of the Limited Interpretation (I) by the validator.",
    )
    next_step_review = fields.Selection(
        string="Next Step Review",
        selection=REVIEW_SELECTION,
        help="Review of the Next Step (L) by the validator.",
    )
    review_result = fields.Selection(
        string="Review Result",
        selection=REVIEW_SELECTION,
        help="Result of the review of the validator for the student.",
    )
    revision_note = fields.Text(
        string="Revision Note",
        help="What the teacher should revise, written by the validator.",
    )

    @api.depends("context", "observed_behavior", "interpretation", "next_step")
    def _compute_narrative(self):
        """Compute the narrative from the four parts.

        The parts that are filled are stripped and joined with one
        space; empty parts are left out.
        """
        for record in self:
            parts = [
                (part or "").strip()
                for part in (
                    record.context,
                    record.observed_behavior,
                    record.interpretation,
                    record.next_step,
                )
            ]
            record.narrative = " ".join(part for part in parts if part)

    def name_get(self):
        """Return the display name of each line.

        The name reads ``narrative - student``; an empty part is shown
        as ``/``.

        :return: pairs of id and display name.
        :rtype: list
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.narrative_id.name or "/",
                record.student_id.name or "/",
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search lines by narrative number or student name.

        An empty name or a negative operator keeps the standard search.

        :param str name: text typed by the user.
        :param list args: extra domain that restricts the search.
        :param str operator: comparison operator of the search.
        :param int limit: maximum number of results.
        :param int name_get_uid: user the access rights are checked for.
        :return: ids of the matching lines.
        """
        if not name or operator in expression.NEGATIVE_TERM_OPERATORS:
            return super()._name_search(
                name,
                args=args,
                operator=operator,
                limit=limit,
                name_get_uid=name_get_uid,
            )
        domain = [
            "|",
            ("narrative_id.name", operator, name),
            ("student_id.name", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )

    @api.model_create_multi
    def create(self, vals_list):
        """Create lines and refuse them on a narrative not in draft.

        :param list vals_list: values of the lines to create.
        :return: the new lines.
        :rtype: recordset of ``school_character_narrative.line``
        :raises ValidationError: when a line is added to a narrative
            that is not draft.
        :raises UserError: when a review is filled by a user who may
            not, or while the narrative is not waiting for approval.
        """
        narrative_model = self.env["school_character_narrative"]
        ids = [v["narrative_id"] for v in vals_list if v.get("narrative_id")]
        for narrative in narrative_model.browse(ids).sudo():
            if narrative.state != "draft":
                narrative._raise_not_draft()
        if any(field in vals for vals in vals_list for field in REVIEW_FIELDS):
            self._raise_review_not_allowed()
        return super().create(vals_list)

    def write(self, vals):
        """Write lines and guard the draft fields and the review.

        :param dict vals: values to write.
        :return: True
        :rtype: bool
        :raises ValidationError: when a draft field is written on a
            line of a narrative that is not draft.
        :raises UserError: when a review field is written by a user who
            is not a validator, or while the narrative is not waiting
            for approval.
        """
        if any(field in vals for field in DRAFT_ONLY_FIELDS):
            self._check_draft_narrative()
        if any(field in vals for field in REVIEW_FIELDS):
            narratives = self.sudo().mapped("narrative_id")
            is_validator = self.env.user.has_group(VALIDATOR_GROUP)
            waiting = all(narrative.state == "confirm" for narrative in narratives)
            if not (is_validator and waiting):
                self._raise_review_not_allowed()
        return super().write(vals)

    def unlink(self):
        """Delete lines and refuse it on a narrative not in draft.

        :return: True
        :rtype: bool
        :raises ValidationError: when a line of a narrative that is not
            draft is deleted.
        """
        self._check_draft_narrative()
        return super().unlink()

    def _check_draft_narrative(self):
        """Check that the narratives of the lines are draft.

        :raises ValidationError: when a narrative is not draft.
        """
        for narrative in self.sudo().mapped("narrative_id"):
            if narrative.state != "draft":
                narrative._raise_not_draft()

    def _raise_review_not_allowed(self):
        """Raise the error of a review filled by who may not.

        :raises UserError: always.
        """
        error_message = (
            _(
                """
Document: Character Narrative
Context: Fill review
Database ID: %s
Problem: Only a validator can fill the review while the narrative is \
waiting for approval.
Solution: Ask a validator to fill the review once the narrative is \
confirmed
"""
            )
            % (self.ids or "-",)
        )
        raise UserError(error_message)

    @api.constrains("narrative_id", "enrollment_id")
    def _check_enrollment(self):
        """Check the enrollment of the line.

        The enrollment belongs to the homeroom of the narrative, and a
        narrative has one line per enrollment.

        :raises ValidationError: when the enrollment is of another
            homeroom or already has a line on the narrative.
        """
        for record in self:
            if record.enrollment_id.homeroom_id != record.narrative_id.homeroom_id:
                error_message = (
                    _(
                        """
Document: Character Narrative
Context: Save narrative line
Database ID: %s
Problem: The enrollment is not of the homeroom of the narrative.
Solution: Choose an enrollment of the homeroom
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
            domain = [
                ("id", "!=", record.id),
                ("narrative_id", "=", record.narrative_id.id),
                ("enrollment_id", "=", record.enrollment_id.id),
            ]
            if self.sudo().search_count(domain):
                error_message = (
                    _(
                        """
Document: Character Narrative
Context: Save narrative line
Database ID: %s
Problem: The narrative already has a line for this enrollment.
Solution: Edit the existing line instead of adding another one
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
