# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "School Academic - Character Learning",
    "version": "14.0.1.2.3",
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
        "ssi_school_character",
        "ssi_school_character_growth_report",
        "ssi_school_character_evidence",
        "ssi_decorator",
        "ssi_master_data_mixin",
        "ssi_transaction_confirm_mixin",
        "ssi_transaction_done_mixin",
        "ssi_transaction_cancel_mixin",
        "web_tour",
        "web_widget_x2many_2d_matrix",
    ],
    "data": [
        "security/ir_module_category/school_character_narrative.xml",
        "security/res_groups/school_character_narrative_period.xml",
        "security/res_groups/school_character_narrative.xml",
        "security/ir_model_access/school_character_narrative_period.xml",
        "security/ir_model_access/school_character_narrative.xml",
        "security/ir_rule/school_character_narrative.xml",
        "ir_sequence/school_character_narrative.xml",
        "sequence_template/school_character_narrative.xml",
        "approval_template/school_character_narrative.xml",
        "policy_template/school_character_narrative.xml",
        "views/school_report_card_type.xml",
        "views/school_report_card.xml",
        "views/school_character_narrative_period.xml",
        "views/school_character_narrative.xml",
        "views/school_character_narrative_recap.xml",
        "views/school_character_narrative_matrix.xml",
        "views/school_assessment_journal.xml",
        "reports/school_character_narrative.xml",
        "views/assets.xml",
    ],
    "demo": [],
}
