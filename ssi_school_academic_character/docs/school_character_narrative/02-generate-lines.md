# Generate Lines of Character Narrative

> **Module:** `ssi_school_academic_character`\
> **Model:** `school_character_narrative`\
> **Menu:** School > Classroom > Character Narratives (KPIL)\
> **Actor:** user in group `Character Narrative User`\
> **State:** `draft` (unchanged)\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Config:** An active `policy.template` for this model grants `generate_lines_ok` for
  state `draft` to the actor's group.
- **Data:** The homeroom has open enrollments, and its assessment journals hold notes
  inside the period.
- **Access:** User is in group `Character Narrative User`.

## Flow

1. Open the **School > Classroom > Character Narratives (KPIL)** menu.
2. Open the narrative to fill in.
3. Click the **Generate Narrative Lines** button.
4. On the **Narrative Lines** tab, click the line of a student.
5. Read the **Anecdote Summary** and the **Learning Objective Matrix**, and fill in
   **Context (K)**, **Observed Behavior (P)**, **Limited Interpretation (I)** and **Next
   Step (L)**. Edit the **Narrative** when the joined text needs changes.
6. Click **Save**.

## Post-Condition

- The narrative has one line for every open enrollment of the homeroom.
- The **Anecdote Summary** of each line lists the notes of the journals of the homeroom
  that start inside the period, one per row with the date and the note type. Cancelled
  journals are left out.
- The **Learning Objective Matrix** of each line lists every learning objective and
  indicator named in those notes, with the number of **Occurrences** and the **Trend**
  from the thresholds of the school. Notes without a learning objective add no row.
- The matrix is a snapshot: a later change of the school thresholds or of the journals
  shows only after the button is clicked again.
- Clicking the button again adds only the missing lines. The four parts and the
  narrative that were filled in are kept.
