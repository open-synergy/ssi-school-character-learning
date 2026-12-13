# Edit Character Narrative Period

> **Module:** `ssi_school_academic_character`\
> **Model:** `school_character_narrative_period`\
> **Menu:** School > Configuration > Character Learning > Character Narrative Periods\
> **Actor:** user in group `Character Narrative Period`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The period exists.
- **Access:** User is in group `Character Narrative Period`.

## Flow

1. Open the **School > Configuration > Character Learning > Character Narrative
   Periods** menu.
2. Find and open the period to edit.
3. Click the **Edit** button. **(14.0: the form is read-only until Edit)**
4. Change the required fields, for example the **End Date** on the **Period** tab.
5. Click **Save**.

## Post-Condition

- The period is updated with the new values.
- The same checks as on creation apply: the dates do not run backwards and do not
  overlap another period of the same school.
