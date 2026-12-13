# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

from odoo.addons.ssi_decorator import ssi_decorator


class SchoolReportCard(models.Model):
    # Links the report card to the character growth report of the
    # student for the same academic term, shows it on the Character
    # page, and submits and approves it together with the report card.
    _inherit = "school_report_card"

    show_character_section = fields.Boolean(
        string="Show Character Section",
        related="type_id.show_character_section",
        readonly=True,
        compute_sudo=True,
        help="Whether the report card type shows the character section.",
    )
    growth_report_id = fields.Many2one(
        string="Character Growth Report",
        comodel_name="school_character_growth_report",
        compute="_compute_growth_report_id",
        store=True,
        readonly=False,
        compute_sudo=True,
        ondelete="restrict",
        states={"draft": [("readonly", False)]},
        help=(
            "Character growth report of the student for the academic term "
            "of the report card. It is picked automatically when the report "
            "card type shows the character section: the latest report that "
            "is not cancelled."
        ),
    )
    growth_report_line_granularity = fields.Selection(
        string="Character Line Granularity",
        related="growth_report_id.line_granularity",
        readonly=True,
        compute_sudo=True,
        help="Level of detail of the linked character growth report.",
    )
    growth_report_line_ids = fields.One2many(
        string="Character Growth Lines",
        comodel_name="school_character_growth_report.line",
        related="growth_report_id.line_ids",
        readonly=True,
        compute_sudo=True,
        help="Narrative per pillar of the linked character growth report.",
    )
    growth_report_indicator_line_ids = fields.One2many(
        string="Character Indicator Lines",
        comodel_name="school_character_growth_report.indicator_line",
        related="growth_report_id.indicator_line_ids",
        readonly=True,
        compute_sudo=True,
        help="Indicator lines of the linked character growth report.",
    )

    @api.depends("show_character_section", "student_id", "academic_term_id")
    def _compute_growth_report_id(self):
        """Pick the character growth report of the student and term.

        The report is only picked when the report card type shows the
        character section; the latest report that is not cancelled
        wins.

        :return: nothing; assigns ``growth_report_id``
        """
        report_model = self.env["school_character_growth_report"]
        for record in self:
            result = False
            if record.show_character_section:
                result = report_model.search(
                    record._get_growth_report_criteria(),
                    order="date desc, id desc",
                    limit=1,
                )
            record.growth_report_id = result

    def _get_growth_report_criteria(self):
        """Return the domain of the growth report to link automatically.

        Extension point: override to change which report is linked.

        :return: a search domain on ``school_character_growth_report``
        :rtype: list
        """
        self.ensure_one()
        return [
            ("student_id", "=", self.student_id.id),
            ("academic_term_id", "=", self.academic_term_id.id),
            ("state", "!=", "cancel"),
        ]

    @api.constrains("growth_report_id", "student_id", "academic_term_id")
    def _check_growth_report(self):
        """Check that the growth report is of the student and the term.

        :raises ValidationError: when the student or the academic term
            of the growth report differs from the report card.
        """
        for record in self.sudo():
            report = record.growth_report_id
            if not report:
                continue
            if (
                report.student_id != record.student_id
                or report.academic_term_id != record.academic_term_id
            ):
                error_message = (
                    _(
                        """
Document: School Report Card
Context: Save report card
Database ID: %s
Problem: The character growth report is not of the student and the academic \
term of the report card.
Solution: Choose a character growth report of the same student and term
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    @ssi_decorator.post_confirm_action()
    def _60_confirm_growth_report(self):
        """Submit the draft growth report together with the report card.

        Runs as the active user, so the policy and the approvers of the
        growth report still apply.

        :return: nothing
        """
        self.ensure_one()
        report = self.growth_report_id.sudo(False)
        if report and report.state == "draft":
            report.action_confirm()

    @ssi_decorator.post_approve_action()
    def _60_approve_growth_report(self):
        """Approve the submitted growth report together with the report card.

        Runs as the active user and only when that user is an approver
        of the growth report (``approve_ok``). Otherwise the growth
        report keeps waiting for its own approvers.

        :return: nothing
        """
        self.ensure_one()
        report = self.growth_report_id.sudo(False)
        # The policy flags were cached while the report was still draft.
        report.invalidate_cache(fnames=["approve_ok"], ids=report.ids)
        if report and report.state == "confirm" and report.approve_ok:
            report.action_approve_approval()
