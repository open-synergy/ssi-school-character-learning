# Confirm Character Narrative

> **Module:** `ssi_school_academic_character`\
> **Model:** `school_character_narrative`\
> **Menu:** School > Classroom > Character Narratives (KPIL)\
> **Actor:** user in group `Character Narrative User`\
> **State:** `draft` → `confirm`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Config:** An active `policy.template` for this model grants `confirm_ok` for state
  `draft` to the actor's group.
- **Config:** An active `approval.template` for this model matches this record and has
  at least one approver level (the validator group).
- **Access:** User is in group `Character Narrative User`.

## Flow

1. Open the **School > Classroom > Character Narratives (KPIL)** menu.
2. Open the narrative to confirm.
3. Click the **Confirm** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Waiting for Approval**.
- The approval record is created for the validator level of the approval template.
- The lines can no longer be changed by the teacher; only a validator fills in the
  review sheet.
