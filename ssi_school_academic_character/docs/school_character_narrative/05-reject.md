# Reject Character Narrative

> **Module:** `ssi_school_academic_character`\
> **Model:** `school_character_narrative`\
> **Menu:** School > Classroom > Character Narratives (KPIL)\
> **Actor:** user in group `Character Narrative Validator`\
> **State:** `confirm` → `reject`\
> **Requires:** `03-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` for this model grants `reject_ok` for state
  `confirm` to the actor's group.
- **Access:** User is in group `Character Narrative Validator` and is registered as an
  approver on the approval level that is currently pending.

## Flow

1. Open the **School > Classroom > Character Narratives (KPIL)** menu.
2. Open the narrative to reject.
3. Click the **Reject** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Rejected**.
- The teacher can restart the narrative, revise the lines and confirm it again.
