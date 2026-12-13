# Create Character Narrative Period

> **Module:** `ssi_school_academic_character`\
> **Model:** `school_character_narrative_period`\
> **Menu:** School > Configuration > Character Learning > Character Narrative Periods\
> **Actor:** user in group `Character Narrative Period`\
> **State:** `—` → `draft`

## Pre-Condition

- **Data:** The **School** and the **Academic Year** of the period exist.
- **Access:** User is in group `Character Narrative Period`.

## Flow

1. Open the **School > Configuration > Character Learning > Character Narrative
   Periods** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the required fields: **Name**, **Code**.
4. On the **Period** tab, fill in the required fields:
   - **School**: The school the period belongs to.
   - **Academic Year**: The academic year of the period.
   - **Start Date**: First day of the period.
   - **End Date**: Last day of the period. It is not before the start date.
5. Click **Save**.

## Post-Condition

- A new period is created and active.
- Saving is rejected when the start date is after the end date, or when another active
  period of the same school overlaps the dates. Periods of different schools may
  overlap.
