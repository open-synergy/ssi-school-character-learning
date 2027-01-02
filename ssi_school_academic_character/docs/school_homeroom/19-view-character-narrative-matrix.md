# View Character Narrative Matrix of Homeroom

> **Module:** `ssi_school_academic_character`\
> **Model:** `school_homeroom`\
> **Menu:** School > Student Activity > Homerooms\
> **Actor:** user in group `Character Narrative Viewer`\
> **State:** `any` (unchanged)

## Pre-Condition

- **Record:** A **Homeroom** exists, with at least one student enrolled whose enrollment
  is open or done.
- **Data:** At least one **Character Narrative Period** of the school of the homeroom
  exists in the academic year of the homeroom. Without a period the matrix is empty.
- **Access:** User is in group `Character Narrative Viewer`. The cells shown follow the
  data ownership of the user, so a homeroom teacher sees the cells of the own homeroom
  only.
- **Module:** `ssi_school_academic_character` is installed.

## Flow

1. Open the **School > Student Activity > Homerooms** menu.
2. Click the homeroom in the list to open its form.
3. Click the **Character Matrix (KPIL)** smart button at the top right of the form.
4. The matrix opens: one row per student, one column per character narrative period of
   the academic year of the homeroom, from the oldest period to the newest.
5. Read the cell of a student in a period. A done narrative shows its lines **K**,
   **P**, **I** and **L**; a narrative that is not done shows **(Draft…)** only; a
   period without a narrative of the student stays empty.

## Post-Condition

- The matrix shows every student of the homeroom against every period of the academic
  year, in the same column order for all students.
- The matrix is read-only: no cell can be edited and nothing is created or deleted.
- Periods of another academic year do not appear as columns.
