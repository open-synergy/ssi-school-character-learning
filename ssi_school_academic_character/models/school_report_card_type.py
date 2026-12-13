# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class SchoolReportCardType(models.Model):
    # Adds the switch that shows the character section on the report
    # cards of the type. It is off by default.
    _inherit = "school_report_card_type"

    show_character_section = fields.Boolean(
        string="Show Character Section",
        default=False,
        help=(
            "When checked, the report cards of this type are linked to the "
            "character growth report of the student for the same academic "
            "term, show its narrative per pillar on the Character page, and "
            "submit and approve it together with the report card."
        ),
    )
