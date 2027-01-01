# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError
from odoo.osv import expression


class SchoolCharacterGrowthReportIndicatorLine(models.Model):
    """
    Represents a single per-indicator line of a Character Growth Report that
    is compiled Per Indicator. Each line records, for one indicator of the
    selected character curriculum, the occurrence level (for example Always,
    Often, Sometimes, Not Yet) observed for the student, taken from the
    occurrence scale chosen on the report. Lines are grouped by the construct
    (pillar) of their indicator and can only be created or changed while the
    report is a draft.
    """

    _name = "school_character_growth_report.indicator_line"
    _description = "Character Growth Report Indicator Line"
    _order = "report_id, construct_id, sequence, id"

    report_id = fields.Many2one(
        string="# Growth Report",
        comodel_name="school_character_growth_report",
        required=True,
        ondelete="cascade",
        help="The character growth report document this line belongs to.",
    )
    sequence = fields.Integer(
        string="Sequence",
        default=10,
        help="Display order of this line inside its construct.",
    )
    indicator_id = fields.Many2one(
        string="Indicator",
        comodel_name="school_character_indicator",
        required=True,
        ondelete="restrict",
        help="The curriculum indicator whose occurrence is recorded.",
    )
    construct_id = fields.Many2one(
        string="Construct",
        comodel_name="school_character_construct",
        related="indicator_id.construct_id",
        store=True,
        compute_sudo=True,
        help="The construct (pillar) of the indicator, used for grouping.",
    )
    occurrence_scale_id = fields.Many2one(
        string="Occurrence Scale",
        comodel_name="school_character_scale",
        related="report_id.occurrence_scale_id",
        store=False,
        compute_sudo=True,
        help="The occurrence scale of the report, limiting the levels.",
    )
    level_id = fields.Many2one(
        string="Occurrence",
        comodel_name="school_character_level",
        required=False,
        domain="[('scale_id', '=', occurrence_scale_id)]",
        help=(
            "How often the indicator occurs, chosen from the occurrence "
            "scale of the report."
        ),
    )

    def name_get(self):
        """Build the display name of each indicator line.

        The format is ``<report> - <indicator>``.

        :return: list of ``(id, display name)`` tuples
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.report_id.name,
                record.indicator_id.name,
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search indicator lines by the report number or the indicator.

        Negative operators and an empty search term keep the standard
        behaviour.

        :param name: text typed by the user
        :param args: additional search domain
        :param operator: comparison operator
        :param limit: maximum number of results
        :param name_get_uid: user used to check access rights
        :return: ids of the matching records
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
            ("report_id.name", operator, name),
            ("indicator_id.name", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )

    @api.constrains("report_id", "indicator_id")
    def _check_duplicate_indicator(self):
        """Reject a second line of the same indicator in one report.

        :raises ValidationError: when the indicator is already listed
        """
        for record in self.sudo():
            if not record._check_duplicate_indicator_condition():
                error_message = (
                    _(
                        """
Context: Save a growth report indicator line
Database ID: %s
Problem: Indicator %s is listed more than once in the report
Solution: Keep a single line for each indicator
"""
                    )
                    % (record.id, record.indicator_id.display_name)
                )
                raise ValidationError(error_message)

    def _check_duplicate_indicator_condition(self):
        """Tell whether the indicator is unique within the report.

        :return: True when valid; never raises
        """
        self.ensure_one()
        duplicates = self.search_count(
            [
                ("report_id", "=", self.report_id.id),
                ("indicator_id", "=", self.indicator_id.id),
                ("id", "!=", self.id),
            ]
        )
        return not duplicates

    @api.constrains("report_id", "level_id")
    def _check_level_scale(self):
        """Reject a level outside the occurrence scale of the report.

        :raises ValidationError: when the level belongs to another scale
        """
        for record in self.sudo():
            if not record._check_level_scale_condition():
                error_message = (
                    _(
                        """
Context: Save a growth report indicator line
Database ID: %s
Problem: Occurrence %s is not a level of the occurrence scale of the report
Solution: Choose a level of the occurrence scale selected on the report
"""
                    )
                    % (record.id, record.level_id.display_name)
                )
                raise ValidationError(error_message)

    def _check_level_scale_condition(self):
        """Tell whether the level belongs to the report occurrence scale.

        :return: True when valid; never raises
        """
        self.ensure_one()
        if not self.level_id:
            return True
        return self.level_id.scale_id == self.report_id.occurrence_scale_id

    def _check_report_draft(self, action):
        """Block changes to the lines of a report that left draft.

        :param action: label of the attempted change for the message
        :raises UserError: when a related report is not a draft
        """
        for record in self.sudo():
            if record.report_id.state != "draft":
                error_message = (
                    _(
                        """
Context: %s a growth report indicator line
Database ID: %s
Problem: Indicator lines can only be changed while the report is a draft
Solution: Restart the report to draft before changing its indicator lines
"""
                    )
                    % (action, record.id)
                )
                raise UserError(error_message)

    @api.model_create_multi
    def create(self, vals_list):
        """Create lines, only for reports that are still draft.

        :param vals_list: list of value dictionaries
        :return: the created lines
        :raises UserError: when the report is not a draft
        """
        records = super().create(vals_list)
        records._check_report_draft("Create")
        return records

    def write(self, vals):
        """Change lines, only while their report is a draft.

        :param vals: values to write
        :return: result of the write
        :raises UserError: when the report is not a draft
        """
        self._check_report_draft("Update")
        return super().write(vals)

    def unlink(self):
        """Delete lines, only while their report is a draft.

        :return: result of the unlink
        :raises UserError: when the report is not a draft
        """
        self._check_report_draft("Delete")
        return super().unlink()
