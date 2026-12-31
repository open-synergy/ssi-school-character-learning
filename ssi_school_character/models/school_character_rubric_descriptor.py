# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models
from odoo.osv import expression


class SchoolCharacterRubricDescriptor(
    models.Model
):  # pylint: disable=too-few-public-methods
    """
    Represents one descriptor line of a Character Rubric: the criteria that
    describe performance at a single level of the rubric's scale, per the
    ICLAD v2.3 assessment section (Bab 8). A descriptor cannot exist without
    its parent rubric, so it is a child model, not master data.
    """

    _name = "school_character_rubric.descriptor"
    _description = "Character Rubric - Descriptor"
    _order = "rubric_id, level_id, id"

    rubric_id = fields.Many2one(
        string="# Rubric",
        comodel_name="school_character_rubric",
        required=True,
        ondelete="cascade",
        help="Rubric this descriptor belongs to.",
    )
    level_id = fields.Many2one(
        string="Level",
        comodel_name="school_character_level",
        required=True,
        help="Scale level this descriptor describes.",
    )
    descriptor = fields.Text(
        string="Descriptor",
        help="Description of what performance at this level looks like.",
    )
    criteria = fields.Text(
        string="Criteria",
        help="Concrete, observable criteria used to decide whether a learner "
        "is at this level.",
    )

    def name_get(self):
        """Show each descriptor as its rubric name and level name.

        The model has no ``name`` field, so without this override a
        Many2one would list the descriptors as ``model,id``.

        :return: list of ``(id, "<rubric> - <level>")`` tuples, with ``/``
            standing in for an empty name
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.rubric_id.name or "/",
                record.level_id.name or "/",
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search descriptors by rubric name or level name.

        An empty text or a negative operator falls back to the default
        behaviour.

        :param name: Text typed by the user.
        :param args: Extra domain to AND with the match.
        :param operator: Comparison operator for ``name``.
        :param limit: Maximum number of results.
        :param name_get_uid: User used for the access rights check.
        :return: List of matching record ids.
        :rtype: list[int]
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
            ("rubric_id.name", operator, name),
            ("level_id.name", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )
