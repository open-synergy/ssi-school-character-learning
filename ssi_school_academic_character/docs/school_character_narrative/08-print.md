# Print Character Narrative

> **Module:** `ssi_school_academic_character`\
> **Model:** `school_character_narrative`\
> **Menu:** School > Classroom > Character Narratives (KPIL)\
> **Actor:** user in group `Character Narrative Viewer`\
> **State:** `any` (unchanged)\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The narrative exists in any status.
- **Data:** The lines hold the four parts of the narrative.
- **Access:** User is in group `Character Narrative Viewer`.

## Flow

1. Open the **School > Classroom > Character Narratives (KPIL)** menu.
2. Open the record to print.
3. Click the **Print** button in the toolbar.
4. Select **Character Narrative (KPIL)**.
5. Open the downloaded PDF file.

## Post-Condition

- The PDF lists each student with Context (K), Observed Behavior (P), Limited
  Interpretation (I), Next Step (L) and the narrative, followed by the review result and
  the revision note when they are filled in.
- The status of the narrative is unchanged.
