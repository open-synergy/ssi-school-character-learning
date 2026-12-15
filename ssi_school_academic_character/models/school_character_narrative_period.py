# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class SchoolCharacterNarrativePeriod(models.Model):
    """Represents a period of the character narrative of one school.

    A school sets the periods its homeroom teachers write a character
    narrative (KAPIL) for, as a start date and an end date, so schools
    of the same foundation can follow different policies. The periods
    of one school never overlap, while the periods of different
    schools may.
    """

    _name = "school_character_narrative_period"
    _inherit = ["mixin.master_data"]
    _description = "Character Narrative Period"
    _order = "school_id, date_start, id"

    school_id = fields.Many2one(
        string="School",
        comodel_name="school",
        required=True,
        ondelete="restrict",
        help="School this period belongs to. The character narrative of "
        "a homeroom of another school cannot use it.",
    )
    academic_year_id = fields.Many2one(
        string="Academic Year",
        comodel_name="school_academic_year",
        required=True,
        ondelete="restrict",
        help="Academic year the period belongs to.",
    )
    date_start = fields.Date(
        string="Start Date",
        required=True,
        help="First day of the period. The journal of a week belongs "
        "to the period its start date falls in.",
    )
    date_end = fields.Date(
        string="End Date",
        required=True,
        help="Last day of the period. It is not before the start date.",
    )

    def unlink(self):
        """Delete periods and refuse it on a period a narrative uses.

        :return: True
        :rtype: bool
        :raises UserError: when a character narrative uses a period.
        """
        self._check_unused_period()
        return super().unlink()

    def _check_unused_period(self):
        """Check that no character narrative uses the periods.

        Every narrative counts, whatever its state and owner, so the
        record rules are ignored.

        :raises UserError: when a character narrative uses a period.
        """
        narrative_model = self.env["school_character_narrative"].sudo()
        for record in self:
            if narrative_model.search_count([("period_id", "=", record.id)]):
                error_message = (
                    _(
                        """
Document: Character Narrative Period
Context: Delete period
Database ID: %s
Problem: The period is used by a character narrative.
Solution: Archive the period instead of deleting it
"""
                    )
                    % (record.id,)
                )
                raise UserError(error_message)

    @api.constrains("date_start", "date_end")
    def _check_date_range(self):
        """Check that the period does not end before it starts.

        :raises ValidationError: when the start date is after the end
            date.
        """
        for record in self:
            if record.date_start and record.date_end:
                if record.date_start > record.date_end:
                    error_message = (
                        _(
                            """
Document: Character Narrative Period
Context: Save period
Database ID: %s
Problem: The start date is after the end date.
Solution: Change the start date or the end date
"""
                        )
                        % (record.id,)
                    )
                    raise ValidationError(error_message)

    @api.constrains("school_id", "date_start", "date_end", "active")
    def _check_overlap(self):
        """Check that an active period does not overlap another one.

        Only the periods of the same school are compared, and the
        record rules are ignored so a period of another user counts.

        :raises ValidationError: when another active period of the same
            school overlaps this one.
        """
        for record in self.filtered(lambda r: r.active):
            if not (record.date_start and record.date_end):
                continue
            domain = [
                ("id", "!=", record.id),
                ("school_id", "=", record.school_id.id),
                ("date_start", "<=", record.date_end),
                ("date_end", ">=", record.date_start),
            ]
            if self.sudo().search_count(domain):
                error_message = (
                    _(
                        """
Document: Character Narrative Period
Context: Save period
Database ID: %s
Problem: The period overlaps another period of the same school.
Solution: Change the dates so the periods of the school do not overlap
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
