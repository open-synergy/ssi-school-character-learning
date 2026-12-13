# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "School Academic - Character Learning",
    "version": "14.0.1.0.0",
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
        "ssi_school_academic",
        "ssi_school_character_growth_report",
        "ssi_school_character_evidence",
        "web_tour",
    ],
    "data": [
        "views/school_report_card_type.xml",
        "views/school_report_card.xml",
        "views/school_assessment_journal.xml",
        "views/assets.xml",
    ],
    "demo": [],
}
