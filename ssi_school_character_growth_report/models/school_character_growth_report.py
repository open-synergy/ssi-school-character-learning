# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

from odoo.addons.ssi_decorator import ssi_decorator


class SchoolCharacterGrowthReport(models.Model):
    """
    Represents a Character Growth Profile / Report document: the formative,
    narrative growth report of one student's character for one academic term
    (ICLAD v2.3 Reporting, Bab 14 & Growth Profile, Bab 21). The header gathers
    the student, the academic year and term, the homeroom teacher, the learning
    pathway, and the calibration session that validates the scoring, together
    with an overall narrative. Per-construct detail (the achieved level, the
    growth narrative, the feedforward next step, and the linked evidence) is
    kept on the report lines.

    This is a transactional document with a full approval workflow:
    Draft -> Confirm -> Approve -> Open -> Done / Cancel. Levels and narrative
    are configured per school; nothing is hardcoded. The report is deliberately
    NON-labeling, NON-ranking, and carries no moral score.

    DATA GOVERNANCE BOUNDARY (ICLAD Bab 17 & Bab 14): this report holds NO link
    to any discipline, counseling, psychological-test, or safeguarding record.
    Its only admissible evidence source is the legitimate character evidence
    linked through the report lines' evidence entries. The narrative fields are
    free-text "growth language" (ICLAD Bab 14.4) with no fixed labels or scores.
    """

    _name = "school_character_growth_report"
    _inherit = [
        "mixin.transaction_cancel",
        "mixin.transaction_done",
        "mixin.transaction_open",
        "mixin.transaction_confirm",
    ]
    _description = "Character Growth Report"

    # Multiple Approval Attribute
    _approval_from_state = "draft"
    _approval_to_state = "open"
    _approval_state = "confirm"
    _after_approved_method = "action_open"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True
    _automatically_insert_open_policy_fields = False
    _automatically_insert_open_button = False

    _statusbar_visible_label = "draft,confirm,open,done"
    _policy_field_order = [
        "confirm_ok",
        "approve_ok",
        "reject_ok",
        "restart_approval_ok",
        "done_ok",
        "cancel_ok",
        "restart_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_confirm",
        "action_approve_approval",
        "action_reject_approval",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "action_done",
        "action_restart",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_confirm",
        "dom_reject",
        "dom_open",
        "dom_done",
        "dom_cancel",
    ]

    # Sequence attribute
    _create_sequence_state = "open"

    date = fields.Date(
        string="Document Date",
        default=lambda self: fields.Date.context_today(self),
        required=True,
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help="The date this Character Growth Report document was drawn up.",
    )
    student_id = fields.Many2one(
        string="Student",
        comodel_name="school_student",
        required=True,
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help="The student whose character growth this report profiles.",
    )
    academic_year_id = fields.Many2one(
        string="Academic Year",
        comodel_name="school_academic_year",
        required=False,
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help="The academic year this growth report covers.",
    )
    academic_term_id = fields.Many2one(
        string="Academic Term",
        comodel_name="school_academic_term",
        required=False,
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help="The academic term this growth report covers.",
    )
    homeroom_teacher_id = fields.Many2one(
        string="Homeroom Teacher",
        comodel_name="school_teacher",
        required=False,
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help="The homeroom teacher who compiles this growth report.",
    )
    pathway = fields.Selection(
        string="Pathway",
        selection=[
            ("lite", "Lite"),
            ("core", "Core"),
            ("full", "Full"),
        ],
        required=False,
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help=(
            "The character-learning pathway (lite/core/full) this report is "
            "compiled at, chosen per school."
        ),
    )
    calibration_id = fields.Many2one(
        string="Calibration",
        comodel_name="school_character_calibration",
        required=False,
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help=(
            "The teacher calibration session that validates the scoring behind "
            "this report, kept as a validation reference."
        ),
    )
    overall_narrative = fields.Text(
        string="Overall Narrative",
        required=False,
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help=(
            "The overall, formative growth narrative for the student across "
            "this term, phrased as growth language (ICLAD Bab 14.4). Free text "
            "with no fixed labels or scores."
        ),
    )
    line_ids = fields.One2many(
        string="Growth Lines",
        comodel_name="school_character_growth_report.line",
        inverse_name="report_id",
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help=(
            "The per-construct growth lines: for each construct the achieved "
            "level, the growth narrative, the feedforward next step, and the "
            "linked character evidence."
        ),
    )

    line_granularity = fields.Selection(
        string="Line Granularity",
        selection=[
            ("construct", "Per Construct"),
            ("indicator", "Per Indicator"),
        ],
        default="construct",
        required=True,
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help=(
            "Level of detail of this report. Per Construct keeps one "
            "growth line per construct (the default). Per Indicator "
            "additionally records an occurrence level for each indicator "
            "of the character curriculum of the student's grade."
        ),
    )
    curriculum_id = fields.Many2one(
        string="Character Curriculum",
        comodel_name="school_character_curriculum",
        required=False,
        ondelete="restrict",
        domain=(
            "[('state', '=', 'open'),"
            " '|', ('academic_term_id', '=', False),"
            " ('academic_term_id', '=', academic_term_id)]"
        ),
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help=(
            "The approved character curriculum of the student's grade "
            "whose indicators are listed in the indicator lines. Required "
            "when the line granularity is Per Indicator."
        ),
    )
    occurrence_scale_id = fields.Many2one(
        string="Occurrence Scale",
        comodel_name="school_character_scale",
        required=False,
        ondelete="restrict",
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help=(
            "The scale whose levels express how often an indicator "
            "occurs (for example Always, Often, Sometimes, Not Yet). "
            "Required when the line granularity is Per Indicator."
        ),
    )
    indicator_line_ids = fields.One2many(
        string="Indicator Lines",
        comodel_name="school_character_growth_report.indicator_line",
        inverse_name="report_id",
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help=(
            "The per-indicator lines: for each indicator of the selected "
            "curriculum, the occurrence level observed for the student."
        ),
    )

    @api.constrains(
        "line_granularity",
        "curriculum_id",
        "occurrence_scale_id",
    )
    def _check_indicator_mode_setup(self):
        """Reject Per Indicator reports without curriculum or scale.

        :raises ValidationError: when the indicator condition fails
        """
        for record in self.sudo():
            if not record._check_indicator_mode_setup_condition():
                error_message = (
                    _(
                        """
Context: Save a character growth report per indicator
Database ID: %s
Problem: Per Indicator needs a character curriculum and an occurrence scale
Solution: Select both the character curriculum and the occurrence scale
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_indicator_mode_setup_condition(self):
        """Tell whether the Per Indicator setup is complete.

        Extension point: override to relax or tighten the rule.

        :return: True when valid; never raises
        """
        self.ensure_one()
        if self.line_granularity != "indicator":
            return True
        return bool(self.curriculum_id and self.occurrence_scale_id)

    def action_generate_indicator_lines(self):
        """Create one indicator line per curriculum indicator.

        The button is shown in draft for Per Indicator reports. Existing
        lines and their occurrence levels are kept.

        :return: nothing; the indicator lines are refreshed in place
        """
        for record in self.sudo():
            record._generate_indicator_lines()

    def _generate_indicator_lines(self):
        """Add the missing indicator lines of the selected curriculum.

        Walks the curriculum lines in order, then their indicators, and
        creates one line for every unique indicator that has no line yet.
        Lines already present are neither changed nor deleted.

        :raises UserError: when the report is not a draft Per Indicator one
        """
        self.ensure_one()
        if self.state != "draft" or self.line_granularity != "indicator":
            error_message = (
                _(
                    """
Context: Generate indicator lines
Database ID: %s
Problem: Indicator lines can only be generated for a draft report per indicator
Solution: Use a draft report with the Per Indicator granularity
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)
        line_model = self.env["school_character_growth_report.indicator_line"]
        known = self.indicator_line_ids.mapped("indicator_id")
        sequence = max(self.indicator_line_ids.mapped("sequence") or [0])
        vals_list = []
        for curriculum_line in self.curriculum_id.line_ids:
            for indicator in curriculum_line.indicator_ids:
                if indicator in known:
                    continue
                known |= indicator
                sequence += 10
                vals_list.append(
                    {
                        "report_id": self.id,
                        "indicator_id": indicator.id,
                        "sequence": sequence,
                    }
                )
        if vals_list:
            line_model.create(vals_list)

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch

    @api.model
    def _get_policy_field(self):
        """Register this model's policy fields for ``mixin.policy``.

        ``open_ok`` (from ``mixin.transaction_open``) must be listed
        here too, alongside the existing ``_policy_field_order``.

        :return: the base policy fields of the standard four-mixin
            workflow combo
        """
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
            "open_ok",
        ]
        res += policy_field
        return res
