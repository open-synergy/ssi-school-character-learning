# Restart Character Narrative

> **Module:** `ssi_school_academic_character`\
> **Model:** `school_character_narrative`\
> **Menu:** School > Classroom > Character Narratives (KPIL)\
> **Actor:** user in group `Character Narrative Validator`\
> **State:** `cancel` | `reject` → `draft`\
> **Requires:** `06-cancel`

## Pre-Condition

- **Record:** Status is **Cancelled** or **Rejected**.
- **Config:** An active `policy.template` for this model grants `restart_ok` for that
  state to the actor's group.
- **Access:** User is in group `Character Narrative Validator`.

## Flow

1. Open the **School > Classroom > Character Narratives (KPIL)** menu.
2. Open the narrative to restart.
3. Click the **Restart** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status returns to **Draft** and the lines can be changed again.
- The approval records are removed. A later Confirm starts the approval from the
  beginning.
- Restarting is rejected when another narrative that is not cancelled already exists for
  the same homeroom and period.
