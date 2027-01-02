# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

from odoo.addons.ssi_decorator import ssi_decorator


class SchoolCharacterNarrative(models.Model):
    """Represents the character narrative (KPIL) of one homeroom.

    The homeroom teacher writes one narrative per homeroom and period.
    It has one line per student with four parts: Context (K), Observed
    Behavior (P), Limited Interpretation (I) and Next Step (L), which
    are joined into an editable narrative. The anecdotal notes of the
    assessment journals of the period are collected on each line. It is
    made in draft, confirmed, reviewed by a validator and approved, and
    thereby done. The period is chosen from the periods of the school
    of the homeroom. A homeroom has at most one narrative that is not
    cancelled per period.
    """

    _name = "school_character_narrative"
    _inherit = [
        "mixin.transaction_cancel",
        "mixin.transaction_done",
        "mixin.transaction_confirm",
    ]
    _description = "Character Narrative (KPIL)"
    _order = "date_start desc, id desc"

    # Multiple approval attribute
    _approval_from_state = "draft"
    _approval_to_state = "done"
    _approval_state = "confirm"
    _after_approved_method = "action_done"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True
    _automatically_insert_done_policy_fields = False
    _automatically_insert_done_button = False

    _statusbar_visible_label = "draft,confirm,done"
    _policy_field_order = [
        "confirm_ok",
        "approve_ok",
        "reject_ok",
        "restart_approval_ok",
        "cancel_ok",
        "restart_ok",
        "done_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_confirm",
        "action_approve_approval",
        "action_reject_approval",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "action_restart",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_confirm",
        "dom_reject",
        "dom_done",
        "dom_cancel",
    ]

    # Sequence attribute
    _create_sequence_state = "done"

    # Fields that can only be written while the narrative is draft.
    _draft_only_fields = [
        "homeroom_id",
        "period_id",
    ]

    # Redeclare the state selection so that the translation entries of
    # the state values belong to this module. The values and labels are
    # identical with the mixins, only the module is recorded.
    state = fields.Selection(
        selection_add=[
            ("draft", "Draft"),
            ("confirm", "Waiting for Approval"),
            ("reject", "Rejected"),
            ("done", "Done"),
            ("cancel", "Cancelled"),
        ],
        ondelete={
            "confirm": "set default",
            "reject": "set default",
            "done": "set default",
            "cancel": "set default",
        },
    )

    homeroom_id = fields.Many2one(
        string="Homeroom",
        comodel_name="school_homeroom",
        required=True,
        ondelete="restrict",
        domain="[('state', '=', 'open')]",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Open homeroom the narrative is written for. The lines "
        "are the open enrollments of this homeroom.",
    )
    school_id = fields.Many2one(
        string="School",
        comodel_name="school",
        related="homeroom_id.school_id",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="School of the selected Homeroom.",
    )
    academic_year_id = fields.Many2one(
        string="Academic Year",
        comodel_name="school_academic_year",
        related="homeroom_id.academic_year_id",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="Academic year of the selected Homeroom.",
    )
    grade_id = fields.Many2one(
        string="Grade",
        comodel_name="school_grade",
        related="homeroom_id.grade_id",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="Grade of the selected Homeroom.",
    )
    grade_class_id = fields.Many2one(
        string="Grade Class",
        comodel_name="school_grade_class",
        related="homeroom_id.grade_class_id",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="Grade class of the selected Homeroom.",
    )
    teacher_id = fields.Many2one(
        string="Homeroom Teacher",
        comodel_name="school_teacher",
        compute="_compute_teacher_id",
        store=True,
        readonly=False,
        compute_sudo=True,
        ondelete="restrict",
        states={"draft": [("readonly", False)]},
        help="Teacher who writes the narrative. It is the homeroom "
        "teacher of the selected Homeroom and can be changed in draft.",
    )
    period_id = fields.Many2one(
        string="Period",
        comodel_name="school_character_narrative_period",
        required=True,
        ondelete="restrict",
        domain="[('school_id', '=', school_id)]",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Period the narrative is written for. It must be a period "
        "of the school of the homeroom.",
    )
    date_start = fields.Date(
        string="Start Date",
        related="period_id.date_start",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="First day of the selected Period. It is also the date the "
        "document number is generated from.",
    )
    date_end = fields.Date(
        string="End Date",
        related="period_id.date_end",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="Last day of the selected Period.",
    )
    line_ids = fields.One2many(
        string="Lines",
        comodel_name="school_character_narrative.line",
        inverse_name="narrative_id",
        copy=False,
        help="One line per student, with the four parts of the "
        "narrative and the review of the validator.",
    )
    generate_lines_ok = fields.Boolean(
        string="Can Generate Narrative Lines",
        compute="_compute_policy",
        store=False,
        compute_sudo=True,
        help="Policy that determines whether the Generate Narrative "
        "Lines button is visible.",
    )

    @api.depends("homeroom_id")
    def _compute_teacher_id(self):
        """Compute the teacher of the narrative from the homeroom.

        Fills the homeroom teacher of the selected Homeroom; the
        value can be changed in draft.
        """
        for record in self:
            result = False
            if record.homeroom_id:
                result = record.homeroom_id.teacher_id
            record.teacher_id = result

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch

    @api.model
    def _get_policy_field(self):
        res = super()._get_policy_field()
        policy_field = [
            "confirm_ok",
            "approve_ok",
            "reject_ok",
            "restart_approval_ok",
            "done_ok",
            "cancel_ok",
            "restart_ok",
            "manual_number_ok",
            "generate_lines_ok",
        ]
        res += policy_field
        return res

    def write(self, vals):
        """Write the narrative and refuse changes outside draft.

        :param dict vals: values to write.
        :return: True
        :rtype: bool
        :raises ValidationError: when a field that is only editable in
            draft is written on a narrative that is not draft.
        """
        if any(field in vals for field in self._draft_only_fields):
            for record in self.filtered(lambda r: r.state != "draft"):
                record._raise_not_draft()
        return super().write(vals)

    def _raise_not_draft(self):
        """Raise the error of a change outside draft.

        :raises ValidationError: always.
        """
        self.ensure_one()
        error_message = (
            _(
                """
Document: Character Narrative
Context: Change narrative
Database ID: %s
Problem: The narrative can only be changed in draft state.
Solution: Restart the document before changing it
"""
            )
            % (self.id,)
        )
        raise ValidationError(error_message)

    def action_generate_lines(self):
        """Fill the lines and the anecdote summary of each narrative.

        Adds a line for every open enrollment of the homeroom that has
        none, then refreshes the anecdote summary and the learning
        objective matrix of every line from the journals of the
        period. The four parts and the narrative of
        a line are never touched, so the button can be clicked again.
        The button is shown according to the ``generate_lines_ok``
        policy.

        :return: nothing
        """
        for record in self.sudo():
            record._generate_lines()

    def _generate_lines(self):
        """Add the missing lines and refresh the summaries and matrices.

        :raises ValidationError: when the narrative is not draft.
        :return: nothing
        """
        self.ensure_one()
        if self.state != "draft":
            self._raise_not_draft()
        enrollments = self.homeroom_id.enrollment_ids.filtered(
            lambda r: r.state == "open"
        )
        existing = self.line_ids.mapped("enrollment_id")
        created = self.env["school_character_narrative.line"].create(
            [
                {"narrative_id": self.id, "enrollment_id": enrollment.id}
                for enrollment in enrollments - existing
            ]
        )
        journal_lines = self.env["school_assessment_journal_line"].search(
            self._get_journal_line_domain(), order="date, id"
        )
        note_types = dict(
            self.env["school_assessment_journal_line"]
            ._fields["note_type"]
            ._description_selection(self.env)
        )
        for line in self.line_ids | created:
            notes = journal_lines.filtered(
                lambda r, line=line: r.enrollment_id == line.enrollment_id
            )
            summary = "\n".join(
                "%s [%s] %s" % (note.date, note_types.get(note.note_type), note.note)
                for note in notes
            )
            line.anecdote_summary = summary
            self._replace_objective_matrix(line, notes)

    def _replace_objective_matrix(self, line, notes):
        """Replace the learning objective matrix of a line.

        The rows of the line are deleted and made again, one per pair
        of learning objective and indicator of the notes that name a
        learning objective. The trend comes from the thresholds of the
        school of the homeroom at this moment.

        :param line: the ``school_character_narrative.line`` to fill.
        :param notes: the journal lines of the student of the line.
        :return: nothing
        """
        self.ensure_one()
        line.objective_matrix_ids.unlink()
        counts = {}
        for note in notes.filtered("objective_id"):
            key = (note.objective_id.id, note.indicator_id.id)
            counts[key] = counts.get(key, 0) + 1
        school = self.homeroom_id.school_id
        self.env["school_character_narrative.line_objective"].create(
            [
                {
                    "line_id": line.id,
                    "objective_id": objective_id,
                    "indicator_id": indicator_id,
                    "occurrence_count": count,
                    "trend": school._get_assessment_trend(count),
                }
                for (objective_id, indicator_id), count in counts.items()
            ]
        )

    def _get_journal_line_domain(self):
        """Return the domain of the journal lines collected as notes.

        Extension point: a line is collected when its note is filled and
        its journal belongs to the homeroom, is not cancelled and starts
        inside the period, whatever the note type is.

        :return: a search domain on ``school_assessment_journal_line``
        :rtype: list
        """
        self.ensure_one()
        return [
            ("journal_id.homeroom_id", "=", self.homeroom_id.id),
            ("journal_id.state", "!=", "cancel"),
            ("journal_id.date_start", ">=", self.date_start),
            ("journal_id.date_start", "<=", self.date_end),
            ("note", "!=", False),
        ]

    @api.constrains("homeroom_id", "period_id")
    def _check_period_school(self):
        """Check that the period belongs to the school of the homeroom.

        :raises ValidationError: when the school of the period is not
            the school of the homeroom.
        """
        for record in self:
            if record.period_id.school_id != record.homeroom_id.school_id:
                error_message = (
                    _(
                        """
Document: Character Narrative
Context: Save narrative
Database ID: %s
Problem: The period is not a period of the school of the homeroom.
Solution: Choose a period of the school of the homeroom
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    @api.constrains("homeroom_id", "period_id", "state")
    def _check_unique_narrative(self):
        """Check that a narrative is written once per homeroom and period.

        Cancelled narratives are not counted. The search ignores the
        record rules, so a narrative of another user is counted too.

        :raises ValidationError: when another narrative that is not
            cancelled exists for the same homeroom and period.
        """
        for record in self.filtered(lambda r: r.state != "cancel"):
            domain = [
                ("id", "!=", record.id),
                ("homeroom_id", "=", record.homeroom_id.id),
                ("period_id", "=", record.period_id.id),
                ("state", "!=", "cancel"),
            ]
            if self.sudo().search_count(domain):
                error_message = (
                    _(
                        """
Document: Character Narrative
Context: Save narrative
Database ID: %s
Problem: A character narrative already exists for this homeroom and period.
Solution: Cancel the other narrative or choose another period
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
