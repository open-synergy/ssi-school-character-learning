# Read Previous Narrative Plan on School Assessment Journal

> **Module:** `ssi_school_academic_character`\
> **Extends:** ssi_school_academic — model `school_assessment_journal`, action `01-create`

## Additional Pre-Condition

- **Module:** `ssi_school_academic_character` is installed.
- **Data:** A **Character Narrative** of the same homeroom exists, is not cancelled, and
  its period ended before the start date of the journal. At least one line has a **Next
  Step (L)**.

## Additional Fields

- **Next Week Plan (from Character Narrative)** (Journal, top of the form): Read-only
  text with one row per student, written as `<nickname or name>: <next step>`. It comes
  from the narrative of the latest period that ended before the start date of the
  journal.

## Modified Flow

- Anchor: after Flow step 3 of the base `01-create` instruction (fill in the required
  fields), once the **Homeroom** and the **Start Date** are set.
  1. Read the blue banner above the form. It lists the next step of each student.
  2. Use it when typing the **Next Week Plan & Follow-up** of the journal.

## Additional Post-Condition

- The banner is shown only when a previous narrative with next steps exists. A homeroom
  without any earlier narrative shows no banner. Nothing is written to the narrative
  from the journal.
