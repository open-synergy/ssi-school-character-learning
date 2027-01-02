.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

====================================
School Academic - Character Learning
====================================

This module links the academic report card and the assessment journal to the
character learning modules, without adding a new character model.

* The report card type has an option **Show Character Section** (off by default).
* A report card of such a type is linked to the character growth report of the
  student for the same academic term, shows it on a **Character** page, and confirms
  and approves it together with the report card.
* A draft report card is linked automatically as soon as the character growth report of
  the same student and academic term is created, even when the report card was created
  first. When the linked growth report is cancelled, the draft report card is released
  from it and moves to the latest other growth report that is not cancelled, if any. A
  report card that is not draft, or that was linked by hand to another growth report,
  is never changed.
* A journal line can be tagged with character indicators. Each tag records the note
  of the line as evidence on the draft character observation of the student.
* A **Character Narrative Period** master, kept per school, lists the periods the
  homeroom teachers write a character narrative for. The periods of one school never
  overlap.
* A **Character Narrative (KPIL)** is written per homeroom and period. Each student
  has a line with Context (K), Observed Behavior (P), Limited Interpretation (I) and
  Next Step (L), joined into an editable narrative, and an anecdote summary collected
  from the assessment journals of the period. Generating the lines also keeps a
  learning objective matrix per student: how many times each learning objective and
  indicator appears in those journals, with the trend label of the school thresholds.
  A validator reads the Narrative next to the Next Step and fills in the Review Result
  and Revision Note while the narrative waits for approval, and approving it makes it
  done. The narrative can be printed as a PDF.
* A character narrative period that a narrative uses cannot be deleted. Archive it
  instead.
* The **Character Narrative Recap** lists the narratives that are not cancelled per
  student and period, with the review result.
* The assessment journal shows a banner with the Next Step of the previous period of
  the same homeroom.
* The homeroom form has a **Character Matrix (KPIL)** smart button that opens a read-only
  matrix of the students against the character narrative periods of the academic year
  of the homeroom. A done narrative shows its Context (K), Observed Behavior (P),
  Limited Interpretation (I) and Next Step (L) in the cell, a narrative that is not
  done shows a draft mark only, and a period without a narrative stays empty.

Work Instruction
================

* `School Report Card - Review Character Section <docs/school_report_card/12-review-character-section.md>`_
* `School Assessment Journal - Tag Character Indicators <docs/school_assessment_journal/07-tag-character-indicators.md>`_
* `School Assessment Journal - Read Previous Narrative Plan <docs/school_assessment_journal/08-read-previous-narrative-plan.md>`_
* `Character Narrative Period - Create <docs/school_character_narrative_period/01-create.md>`_
* `Character Narrative Period - Edit <docs/school_character_narrative_period/02-edit.md>`_
* `Character Narrative Period - Delete <docs/school_character_narrative_period/03-delete.md>`_
* `Character Narrative - Create <docs/school_character_narrative/01-create.md>`_
* `Character Narrative - Generate Lines <docs/school_character_narrative/02-generate-lines.md>`_
* `Character Narrative - Confirm <docs/school_character_narrative/03-confirm.md>`_
* `Character Narrative - Review and Approve <docs/school_character_narrative/04-review-and-approve.md>`_
* `Character Narrative - Reject <docs/school_character_narrative/05-reject.md>`_
* `Character Narrative - Cancel <docs/school_character_narrative/06-cancel.md>`_
* `Character Narrative - Restart <docs/school_character_narrative/07-restart.md>`_
* `Character Narrative - Print <docs/school_character_narrative/08-print.md>`_
* `Character Narrative Recap - View Recap <docs/school_character_narrative_recap/01-view-recap.md>`_
* `School Homeroom - View Character Narrative Matrix <docs/school_homeroom/19-view-character-narrative-matrix.md>`_

Installation
============

To install this module, you need to:

* Install the modules ``ssi_school_academic``, ``ssi_school_character_growth_report``
  and ``ssi_school_character_evidence``, and the OCA module
  ``web_widget_x2many_2d_matrix`` for the character narrative matrix.
