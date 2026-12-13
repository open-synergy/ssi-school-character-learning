# Tag Character Indicators on School Assessment Journal

> **Module:** `ssi_school_academic_character`\
> **Extends:** ssi_school_academic — model `school_assessment_journal`, action `01-create`

## Additional Pre-Condition

- **Module:** `ssi_school_academic_character` is installed.
- **Record:** The journal status is **Draft** and it has a line for the student.
- **Data:** At least one active, positive **Character Indicator** exists. An indicator
  with a grade is offered only on journals of that grade.

## Additional Fields

- **Character Indicators** (Journal line, **Students** tab): The character indicators
  the note of the line is evidence of. Several indicators can be tagged on one line.

## Modified Flow

- Anchor: after Flow step 4 of the base `01-create` instruction (Click **Save**), on the
  **Students** tab.
  1. Click the **Edit** button. **(14.0: the form is read-only until Edit)**
  2. Click the line of the student on the **Students** tab.
  3. Click the **Character Indicators** field of the line and select an indicator.
  4. Click **Save**.

## Modified Validation

- Removing a tag fails when the evidence that was recorded for it already belongs to a
  character observation that is no longer **Draft**. The message says that the character
  evidence of the indicator is already in a processed observation.

## Additional Post-Condition

- For each tag, the note of the line is recorded as evidence on the **Draft** character
  observation of the student for the construct of the indicator and the academic term of
  the journal. When no such observation exists, a new one is created. The context, the
  note, the photos and the teacher of the journal are copied to the evidence.
- Removing a tag deletes the evidence of that tag while its observation is still
  **Draft**.
