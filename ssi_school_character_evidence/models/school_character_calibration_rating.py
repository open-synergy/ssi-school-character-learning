# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models
from odoo.osv import expression


class SchoolCharacterCalibrationRating(models.Model):
    """
    Represents a single rating line of a Teacher Calibration session (ICLAD
    v2.3 Bab 18): the scale level that one participant assigned to one
    calibrated anchor example. Comparing the levels assigned by the different
    participants to the same anchor is what yields the session's inter-rater
    agreement.
    """

    _name = "school_character_calibration.rating"
    _description = "Character Teacher Calibration Rating"
    _order = "calibration_id, anchor_id, id"

    calibration_id = fields.Many2one(
        string="# Calibration",
        comodel_name="school_character_calibration",
        required=True,
        ondelete="cascade",
        help="The calibration session this rating line belongs to.",
    )
    participant_id = fields.Many2one(
        string="Participant",
        comodel_name="school_teacher",
        required=False,
        help="The teacher who gave this rating.",
    )
    anchor_id = fields.Many2one(
        string="Anchor",
        comodel_name="school_character_anchor",
        required=False,
        help="The calibrated anchor example that was rated.",
    )
    assigned_level_id = fields.Many2one(
        string="Assigned Level",
        comodel_name="school_character_level",
        required=False,
        help=(
            "The scale level this participant assigned to the anchor example, "
            "from the configured character scale."
        ),
    )

    def name_get(self):
        """Build the display name of each rating line.

        The format is ``<calibration> - <participant> - <anchor>``. Empty
        parts are left out.

        :return: list of ``(id, display name)`` tuples
        """
        result = []
        for record in self:
            parts = [
                record.calibration_id.name,
                record.participant_id.name,
                record.anchor_id.name,
            ]
            result.append((record.id, " - ".join(part for part in parts if part)))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search rating lines by the parts shown in their display name.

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
            "|",
            ("calibration_id.name", operator, name),
            ("participant_id.name", operator, name),
            ("anchor_id.name", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )
