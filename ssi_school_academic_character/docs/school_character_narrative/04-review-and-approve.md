# Review and Approve Character Narrative

> **Module:** `ssi_school_academic_character`\
> **Model:** `school_character_narrative`\
> **Menu:** School > Classroom > Character Narratives (KPIL)\
> **Actor:** user in group `Character Narrative Validator`\
> **State:** `confirm` → `done`\
> **Requires:** `03-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` for this model grants `approve_ok` for state
  `confirm` to the actor's group.
- **Access:** User is in group `Character Narrative Validator` and is registered as an
  approver on the approval level that is currently pending.

## Flow

1. Open the **School > Classroom > Character Narratives (KPIL)** menu.
2. Open the narrative to review.
3. On the **Narrative Lines** tab, click the line of a student.
4. Read the **Learning Objective Matrix**, then the **Narrative** and the **Next Step
   (L)** shown side by side. In the **Review Sheet (Lembar Kritisi)** section, set the
   **Review Result** and, when it needs revision, write the **Revision Note**.
5. Click **Save** on the line, then repeat from step 3 for the other lines.
6. Click the **Approve** button.
7. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Done** and the document number is generated.
- The **Character Narrative Recap** shows each student with the review result.
- Only a validator can fill in the review sheet, and only while the narrative waits for
  approval. Any other user is told that only a validator can fill in the review.
