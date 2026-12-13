# View Character Narrative Recap

> **Module:** `ssi_school_academic_character`\
> **Model:** `school_character_narrative_recap`\
> **Menu:** School > Classroom > Character Narrative Recap\
> **Actor:** user in group `Character Narrative Viewer`\
> **State:** `any` (unchanged)

## Pre-Condition

- **Data:** At least one character narrative that is not cancelled has lines.
- **Access:** User is in group `Character Narrative Viewer`. The rows shown follow the
  data ownership of the user, so a homeroom teacher sees the narratives of the own
  homeroom only.

## Flow

1. Open the **School > Classroom > Character Narrative Recap** menu.
2. The list opens grouped by **Period**. Expand a period to read the rows of its
   students: nickname, homeroom, status and review result.
3. Click the **Pivot** view button to see the students against the periods.

## Post-Condition

- One row exists per student and period, for the narratives that are not cancelled.
- The recap is read-only and always shows the current data, so no recomputation is
  needed.
