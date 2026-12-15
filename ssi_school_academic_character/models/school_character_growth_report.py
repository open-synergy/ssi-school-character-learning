# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, models


class SchoolCharacterGrowthReport(models.Model):
    # Relinks the draft report cards of the same student and academic
    # term when a growth report is created, changed or cancelled.
    _inherit = "school_character_growth_report"

    @api.model_create_multi
    def create(self, vals_list):
        """Relink the draft report cards of the new growth reports.

        :param list vals_list: values of the growth reports to create
        :return: the created growth reports
        :rtype: recordset
        """
        result = super().create(vals_list)
        result._relink_report_cards(result._get_report_card_pairs())
        return result

    def write(self, vals):
        """Relink the draft report cards when a key field changes.

        The pairs of student and term are collected before and after
        the write, so both the old and the new report cards are
        relinked.

        :param dict vals: values to write
        :return: result of the write
        :rtype: bool
        """
        if not {"student_id", "academic_term_id", "state"} & set(vals):
            return super().write(vals)
        pairs = self._get_report_card_pairs()
        result = super().write(vals)
        pairs |= self._get_report_card_pairs()
        self._relink_report_cards(pairs)
        return result

    def _get_report_card_pairs(self):
        """Return the student and term pairs of the growth reports.

        :return: set of ``(student id, academic term id)`` tuples
        :rtype: set
        """
        result = set()
        for record in self:
            if record.student_id and record.academic_term_id:
                result.add((record.student_id.id, record.academic_term_id.id))
        return result

    def _get_report_cards_to_relink(self, pairs):
        """Return the draft report cards that have to be linked again.

        A report card is returned when its state is draft, it is of one
        of the pairs, and either it has no growth report, or its growth
        report is one of these growth reports that is now cancelled or
        of another student or term. Report cards that are not draft, or
        that are linked by hand to another report, are not returned.

        :param set pairs: ``(student id, academic term id)`` tuples
        :return: the report cards to compute again
        :rtype: recordset
        """
        card_model = self.env["school_report_card"].sudo()
        if not pairs:
            return card_model
        cards = card_model.search(
            [
                ("state", "=", "draft"),
                ("student_id", "in", [pair[0] for pair in pairs]),
                ("academic_term_id", "in", [pair[1] for pair in pairs]),
            ]
        )
        result = card_model
        for card in cards:
            if (card.student_id.id, card.academic_term_id.id) not in pairs:
                continue
            report = card.growth_report_id
            if not report:
                result |= card
            elif report.id in self.ids and (
                report.state == "cancel"
                or report.student_id != card.student_id
                or report.academic_term_id != card.academic_term_id
            ):
                result |= card
        return result

    def _relink_report_cards(self, pairs):
        """Compute again the growth report of the draft report cards.

        Only marks the stored compute field and flushes it, so the
        selection of the growth report stays in one place.

        :param set pairs: ``(student id, academic term id)`` tuples
        :return: nothing
        """
        cards = self._get_report_cards_to_relink(pairs)
        if cards:
            field = cards._fields["growth_report_id"]
            self.env.add_to_compute(field, cards)
            cards.flush(["growth_report_id"])
