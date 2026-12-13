# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class SchoolCharacterObservationEvidence(models.Model):
    # Adds the link to the assessment journal line the evidence was
    # recorded from. The evidence is a snapshot of the line.
    _inherit = "school_character_observation.evidence"

    assessment_journal_line_id = fields.Many2one(
        string="Assessment Journal Line",
        comodel_name="school_assessment_journal_line",
        ondelete="set null",
        index=True,
        help=(
            "Line of the assessment journal this evidence was recorded "
            "from. It is empty for evidence entered by hand."
        ),
    )
