# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Character Learning - Operating Unit",
    "version": "14.0.1.0.1",
    "website": "https://simetri-sinergi.id",
    "author": (
        "OpenSynergy Indonesia, "
        "PT. Simetri Sinergi Indonesia, "
        "Odoo Community Association (OCA)"
    ),
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": [
        "ssi_school_character",
        "ssi_operating_unit_mixin",
        "web_tour",
    ],
    "data": [
        # Security - master data record rules
        "security/ir_rule/school_character_profile.xml",
        "security/ir_rule/school_character_construct.xml",
        "security/ir_rule/school_character_subconstruct.xml",
        "security/ir_rule/school_character_indicator.xml",
        # Views
        "views/school_character_profile.xml",
        "views/assets.xml",
    ],
    "demo": [],
}
