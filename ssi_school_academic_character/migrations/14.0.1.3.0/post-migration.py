# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

import logging

from openupgradelib import openupgrade

_logger = logging.getLogger(__name__)


@openupgrade.migrate()
def migrate(env, version):
    """Link again the draft report cards left without a growth report.

    The stored ``growth_report_id`` was never recomputed when a growth
    report was created or cancelled after the report card, so draft
    report cards of the same student and term stayed unlinked or kept a
    cancelled report.

    :param env: environment of the upgraded database
    :param str version: previous version of the module
    :return: nothing
    """
    cards = (
        env["school_report_card"]
        .with_context(active_test=False)
        .search(
            [
                ("state", "=", "draft"),
                "|",
                ("growth_report_id", "=", False),
                ("growth_report_id.state", "=", "cancel"),
            ]
        )
    )
    env.add_to_compute(cards._fields["growth_report_id"], cards)
    cards.flush(["growth_report_id"])
    _logger.info("Recomputed growth_report_id on %s report card(s).", len(cards))
