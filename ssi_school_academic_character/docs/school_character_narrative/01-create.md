# Create Character Narrative

> **Module:** `ssi_school_academic_character`\
> **Model:** `school_character_narrative`\
> **Menu:** School > Classroom > Character Narratives (KPIL)\
> **Actor:** user in group `Character Narrative User`\
> **State:** `—` → `draft`

## Pre-Condition

- **Data:** A **Homeroom** of the school exists and the **Character Narrative Period**
  of that school exists (see `school_character_narrative_period/01-create.md`).
- **Config:** An active `sequence.template` exists for this model.
- **Access:** User is in group `Character Narrative User`.

## Flow

1. Open the **School > Classroom > Character Narratives (KPIL)** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the required fields:
   - **Homeroom**: The homeroom the narrative is written for. The school, academic year,
     grade, grade class and homeroom teacher are filled from it.
   - **Period**: Choose a period of the school of the homeroom. A period of another
     school is not offered.
4. Click **Save**.

## Post-Condition

- A new character narrative is created in **Draft** status.
- Saving is rejected when the period is not a period of the school of the homeroom, or
  when another narrative that is not cancelled exists for the same homeroom and period.
