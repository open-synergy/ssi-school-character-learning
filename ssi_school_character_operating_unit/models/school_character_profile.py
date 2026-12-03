# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class SchoolCharacterProfile(models.Model):  # pylint: disable=too-few-public-methods
    # Extension: adds the multiple operating unit mixin so a character
    # profile can be tagged with the operating units (branches) it belongs
    # to. An empty list means foundation level (applies to all units).
    _name = "school_character_profile"
    _inherit = [
        "school_character_profile",
        "mixin.multiple_operating_unit",
    ]
