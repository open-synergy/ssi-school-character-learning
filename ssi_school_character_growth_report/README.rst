.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

=======================
Character Growth Report
=======================

Transactional document for the formative, narrative character growth
report of one student per academic term (ICLAD v2.3 Reporting, Bab 14 &
Growth Profile, Bab 21).

* **Growth profile per student** -- one document per student, academic
  year, and term gathers the homeroom teacher, the learning pathway
  (lite/core/full), the validating calibration session, and an overall
  growth narrative.
* **Per-construct growth lines** -- each line records, for one character
  construct, the achieved level from the configured scale, the growth
  narrative, the feedforward next step, and the linked character evidence,
  with a stored evidence count.
* **Optional per-indicator detail** -- a report can be switched from the
  default Per Construct granularity to Per Indicator. The user selects the
  open character curriculum of the student's grade and an occurrence scale
  (for example Always, Often, Sometimes, Not Yet), generates one line per
  indicator of the curriculum, grouped by construct, and chooses the
  occurrence level of each indicator. Reports left on Per Construct behave
  exactly as before.
* **Full approval workflow** -- the report is a document with the standard
  SSI transactional lifecycle Draft -> Confirm -> Approve -> Open -> Done /
  Cancel, with an automatically generated document number.
* **Formative and non-labeling** -- the report is deliberately
  non-labeling, non-ranking, and carries no moral score. The narrative
  fields are free-text growth language with no fixed labels.
* **Data governance boundary** -- the report's only admissible evidence
  source is legitimate character evidence linked through the report lines;
  it holds no link to any discipline, counseling, psychological-test, or
  safeguarding record (ICLAD Bab 17 & Bab 14).


Work Instruction
================

* `Create Character Growth Report <docs/school_character_growth_report/index.html>`_
* `Edit Character Growth Report <docs/school_character_growth_report/index.html>`_
* `Delete Character Growth Report <docs/school_character_growth_report/index.html>`_
* `Confirm Character Growth Report <docs/school_character_growth_report/index.html>`_
* `Approve Character Growth Report <docs/school_character_growth_report/index.html>`_
* `Reject Character Growth Report <docs/school_character_growth_report/index.html>`_
* `Finish Character Growth Report <docs/school_character_growth_report/index.html>`_
* `Cancel Character Growth Report <docs/school_character_growth_report/index.html>`_
* `Restart Character Growth Report <docs/school_character_growth_report/index.html>`_
* `Generate Indicator Lines of Character Growth Report <docs/school_character_growth_report/index.html>`_


Installation
============

To install this module, you need to:

1.  Clone the branch 14.0 of the repository https://github.com/open-synergy/ssi-school-character-learning
2.  Add the path to this repository in your configuration (addons-path)
3.  Update the module list (Must be on developer mode)
4.  Go to menu *Apps -> Apps -> Main Apps*
5.  Search For *Character Growth Report*
6.  Install the module


Bug Tracker
===========

Bugs are tracked on `GitHub Issues
<https://github.com/open-synergy/ssi-school-character-learning/issues>`_. In case of
trouble, please check there if your issue has already been reported. If you
spotted it first, help us smash it by providing detailed and welcomed
feedback.


Credits
=======

Contributors
------------

* Andhitia Rama <andhitia.r@gmail.com>

Maintainer
----------

.. image:: https://simetri-sinergi.id/logo.png
   :alt: PT. Simetri Sinergi Indonesia
   :target: https://simetri-sinergi.id

This module is maintained by the PT. Simetri Sinergi Indonesia.
