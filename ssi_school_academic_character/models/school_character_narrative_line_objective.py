# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models
from odoo.osv import expression


class SchoolCharacterNarrativeLineObjective(models.Model):
    """Represents one row of the learning objective matrix of a student.

    A row tells how many times a learning objective (TP), with its
    indicator (IKTP) when there is one, appears in the assessment
    journal notes of the student in the period of the narrative, and
    the trend label that number earns in the thresholds of the school.
    It is a snapshot taken when the narrative lines are generated: it
    is replaced only when they are generated again.
    """

    _name = "school_character_narrative.line_objective"
    _description = "School Character Narrative Line Objective"
    _order = "line_id, objective_id, indicator_id, id"

    line_id = fields.Many2one(
        string="Narrative Line",
        comodel_name="school_character_narrative.line",
        required=True,
        ondelete="cascade",
        help="Character narrative line this row belongs to.",
    )
    objective_id = fields.Many2one(
        string="Learning Objective",
        comodel_name="school_subject_outcome_objective",
        required=True,
        ondelete="restrict",
        help="Learning objective (TP) noted in the assessment journal.",
    )
    indicator_id = fields.Many2one(
        string="Indicator",
        comodel_name="school_subject_outcome_objective_indicator",
        ondelete="restrict",
        help="Achievement indicator (IKTP) of the learning objective. "
        "Empty when the notes name no indicator.",
    )
    occurrence_count = fields.Integer(
        string="Occurrences",
        help="Number of journal notes of the period that name this "
        "learning objective and indicator.",
    )
    trend = fields.Selection(
        string="Trend",
        selection="_selection_trend",
        help="Trend label the Occurrences earned in the thresholds of "
        "the school when the narrative lines were generated. Empty "
        "when no threshold was reached.",
    )

    @api.model
    def _selection_trend(self):
        """Return the trend labels of the school thresholds.

        :return: pairs of key and translated label of the ``trend``
            field of ``school_assessment_trend_threshold``.
        :rtype: list
        """
        threshold_model = self.env["school_assessment_trend_threshold"]
        return threshold_model._fields["trend"]._description_selection(self.env)

    def name_get(self):
        """Return the display name of each row.

        The name reads ``learning objective - indicator``; an empty
        part is shown as ``/``.

        :return: pairs of id and display name.
        :rtype: list
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.objective_id.display_name or "/",
                record.indicator_id.display_name or "/",
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search rows by learning objective or indicator.

        An empty name or a negative operator keeps the standard search.

        :param str name: text typed by the user.
        :param list args: extra domain that restricts the search.
        :param str operator: comparison operator of the search.
        :param int limit: maximum number of results.
        :param int name_get_uid: user the access rights are checked for.
        :return: ids of the matching rows.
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
            "|",
            ("objective_id.code", operator, name),
            ("objective_id.description", operator, name),
            ("indicator_id.code", operator, name),
            ("indicator_id.description", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )
