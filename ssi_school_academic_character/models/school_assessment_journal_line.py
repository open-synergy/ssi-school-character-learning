# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError


class SchoolAssessmentJournalLine(models.Model):
    # Lets the teacher tag character indicators on a journal line. A
    # tag records the note of the line as evidence on the draft
    # character observation of the student, and removing the tag
    # removes the evidence again.
    _inherit = "school_assessment_journal_line"

    character_indicator_ids = fields.Many2many(
        string="Character Indicators",
        comodel_name="school_character_indicator",
        relation="rel_school_assessment_journal_line_2_character_indicator",
        column1="line_id",
        column2="indicator_id",
        ondelete="restrict",
        help=(
            "Character indicators the note of this line is evidence of. "
            "Each indicator records the note as evidence on the draft "
            "character observation of the student."
        ),
    )
    allowed_character_indicator_ids = fields.Many2many(
        string="Allowed Character Indicators",
        comodel_name="school_character_indicator",
        compute="_compute_allowed_character_indicator_ids",
        compute_sudo=True,
        help="Character indicators that may be tagged on this line.",
    )

    @api.depends("journal_id.grade_id")
    def _compute_allowed_character_indicator_ids(self):
        """Find the character indicators that may be tagged on the line.

        :return: nothing; assigns ``allowed_character_indicator_ids``
        """
        indicator_model = self.env["school_character_indicator"]
        for record in self:
            result = indicator_model.search(record._get_character_indicator_criteria())
            record.allowed_character_indicator_ids = result

    def _get_character_indicator_criteria(self):
        """Return the domain of the indicators that may be tagged.

        Extension point: an indicator must be active and positive, and
        either has no grade or has the grade of the journal.

        :return: a search domain on ``school_character_indicator``
        :rtype: list
        """
        self.ensure_one()
        return [
            ("active", "=", True),
            ("indicator_type", "=", "positive"),
            "|",
            ("grade_id", "=", False),
            ("grade_id", "=", self.journal_id.grade_id.id),
        ]

    def _get_character_observation_domain(self, indicator):
        """Return the domain of the observation that takes the evidence.

        Extension point (also used by operating unit glue modules).

        :param indicator: the ``school_character_indicator`` tagged
        :return: a search domain on ``school_character_observation``
        :rtype: list
        """
        self.ensure_one()
        return [
            ("state", "=", "draft"),
            ("student_id", "=", self.student_id.id),
            ("construct_id", "=", indicator.construct_id.id),
            ("academic_term_id", "=", self.journal_id.academic_term_id.id),
        ]

    def _prepare_character_observation_values(self, indicator):
        """Return the values of a new character observation.

        Extension point (also used by operating unit glue modules).

        :param indicator: the ``school_character_indicator`` tagged
        :return: the values to create the observation with
        :rtype: dict
        """
        self.ensure_one()
        return {
            "student_id": self.student_id.id,
            "construct_id": indicator.construct_id.id,
            "academic_year_id": self.journal_id.academic_year_id.id,
            "academic_term_id": self.journal_id.academic_term_id.id,
        }

    def _prepare_character_evidence_values(self, observation, indicator):
        """Return the values of the evidence made from the line.

        Extension point (also used by operating unit glue modules). The
        photos of the line are shared with the evidence, not copied.

        :param observation: the ``school_character_observation`` that
            takes the evidence
        :param indicator: the ``school_character_indicator`` tagged
        :return: the values to create the evidence with
        :rtype: dict
        """
        self.ensure_one()
        return {
            "observation_id": observation.id,
            "assessment_journal_line_id": self.id,
            "date": self.date or fields.Date.context_today(self),
            "indicator_id": indicator.id,
            "observer_id": self.journal_id.teacher_id.id,
            "source_type": "observation",
            "context": self.context,
            "observed_behavior": self.note,
            "attachment_ids": [(6, 0, self.photo_attachment_ids.ids)],
        }

    @api.model_create_multi
    def create(self, vals_list):
        """Create the lines and record the tagged indicators as evidence.

        :param list vals_list: values of the lines to create.
        :return: the new lines.
        :rtype: recordset of ``school_assessment_journal_line``
        """
        lines = super().create(vals_list)
        for line in lines.filtered("character_indicator_ids"):
            line._sync_character_evidence()
        return lines

    def write(self, vals):
        """Write the lines and follow the tagged indicators.

        :param dict vals: values to write.
        :return: True
        :rtype: bool
        :raises UserError: when a tag is removed whose evidence is
            already in a processed observation.
        """
        result = super().write(vals)
        if "character_indicator_ids" in vals:
            for line in self:
                line._sync_character_evidence()
        return result

    def _sync_character_evidence(self):
        """Make the evidence of the line follow the tagged indicators.

        An indicator tagged without evidence yet gets evidence on the
        draft observation of the student, which is created when there
        is none. An evidence whose indicator is no longer tagged is
        deleted while its observation is still draft. The observations
        and the evidence are handled as the superuser: the right to
        write the journal is the authorization.

        :return: nothing
        :raises UserError: when the evidence of a removed tag is in an
            observation that is not draft.
        """
        self.ensure_one()
        evidence_model = self.env["school_character_observation.evidence"].sudo()
        existing = evidence_model.search([("assessment_journal_line_id", "=", self.id)])
        stale = existing.filtered(
            lambda evidence: evidence.indicator_id not in self.character_indicator_ids
        )
        for evidence in stale:
            if evidence.observation_id.state != "draft":
                error_message = (
                    _(
                        """
Document: School Assessment Journal
Context: Remove character indicator
Database ID: %s
Problem: The character evidence of indicator %s is already in a processed \
observation
Solution: Keep the indicator on the line
"""
                    )
                    % (self.id, evidence.indicator_id.display_name)
                )
                raise UserError(error_message)
        kept_indicators = (existing - stale).mapped("indicator_id")
        stale.unlink()
        for indicator in self.character_indicator_ids - kept_indicators:
            observation = self._get_character_observation(indicator)
            evidence_model.create(
                self._prepare_character_evidence_values(observation, indicator)
            )

    def _get_character_observation(self, indicator):
        """Find the draft observation for the indicator, or create it.

        :param indicator: the ``school_character_indicator`` tagged
        :return: the draft observation that takes the evidence
        :rtype: recordset of ``school_character_observation``
        """
        self.ensure_one()
        observation_model = self.env["school_character_observation"].sudo()
        result = observation_model.search(
            self._get_character_observation_domain(indicator),
            order="id",
            limit=1,
        )
        if not result:
            result = observation_model.create(
                self._prepare_character_observation_values(indicator)
            )
        return result
