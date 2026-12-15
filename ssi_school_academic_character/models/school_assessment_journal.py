# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class SchoolAssessmentJournal(models.Model):
    # Shows the Next Step (L) of the latest character narrative of the
    # homeroom that ended before the journal starts, as a banner at the
    # top of the journal form. It adds a computed text only: the
    # narrative is never written from the journal.
    _inherit = "school_assessment_journal"

    previous_narrative_next_step = fields.Text(
        string="Next Week Plan (from Character Narrative)",
        compute="_compute_previous_narrative_next_step",
        store=False,
        compute_sudo=True,
        help="Next Step (L) of every student, taken from the character "
        "narrative of the same homeroom whose period is the latest one "
        "that ended before the start date of this journal. Narratives "
        "that are cancelled are skipped.",
    )

    @api.depends("homeroom_id", "date_start")
    def _compute_previous_narrative_next_step(self):
        """Compute the next steps of the previous character narrative.

        Finds the narrative of the homeroom, not cancelled, whose
        period ended before the journal starts and ended the latest,
        then writes one row per student that has a next step, as
        ``<nickname or name>: <next step>``.
        """
        narrative_model = self.env["school_character_narrative"]
        for record in self:
            result = False
            if record.homeroom_id and record.date_start:
                narrative = narrative_model.search(
                    [
                        ("homeroom_id", "=", record.homeroom_id.id),
                        ("state", "!=", "cancel"),
                        ("date_end", "<", record.date_start),
                    ],
                    order="date_end desc, id desc",
                    limit=1,
                )
                rows = []
                for line in narrative.line_ids:
                    next_step = (line.next_step or "").strip()
                    if next_step:
                        student = line.student_id
                        name = student.contact_id.nickname or student.name
                        rows.append("%s: %s" % (name, next_step))
                result = "\n".join(rows) or False
            record.previous_narrative_next_step = result
