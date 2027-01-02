# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, fields, models


class SchoolHomeroom(models.Model):
    # Adds the character narrative matrix of the homeroom, opened from
    # a smart button of the form. It adds a read-only one2many to the
    # SQL view and the method that opens the matrix; nothing is stored
    # on the homeroom.
    _inherit = "school_homeroom"

    character_narrative_matrix_ids = fields.One2many(
        string="Character Narrative Matrix",
        comodel_name="school_character_narrative_matrix",
        inverse_name="homeroom_id",
        readonly=True,
        help="Cells of the character narrative matrix of the homeroom: "
        "one per student and per period of the academic year of the "
        "homeroom. The record rules of the character narrative apply.",
    )

    def action_view_character_narrative_matrix(self):
        """Open the character narrative matrix of this homeroom.

        The matrix shows the students against the periods of the
        academic year of the homeroom, read-only.

        :return: an ``ir.actions.act_window`` dict that shows the
            homeroom in the form of the matrix
        """
        for record in self.sudo():
            result = record._view_character_narrative_matrix()
        return result

    def _view_character_narrative_matrix(self):
        """Build the window action of the matrix of this homeroom.

        :return: an ``ir.actions.act_window`` dict on this homeroom
            that uses the form of the matrix
        """
        self.ensure_one()
        view = self.env.ref(
            "ssi_school_academic_character."
            "school_homeroom_character_narrative_matrix_view_form"
        )
        return {
            "type": "ir.actions.act_window",
            "name": _("Character Matrix (KPIL)"),
            "res_model": "school_homeroom",
            "res_id": self.id,
            "view_mode": "form",
            "views": [(view.id, "form")],
            "target": "current",
        }
