# Review Character Section of School Report Card

> **Module:** `ssi_school_academic_character`\
> **Extends:** ssi_school_academic — model `school_report_card`, action `01-create`

## Additional Pre-Condition

- **Module:** `ssi_school_academic_character` is installed.
- **Config:** The **Show Character Section** option is checked on the Report Card Type
  of the report card (**School > Configuration > Subject & Scoring > Report Card
  Types**). It is unchecked by default.
- **Data:** A **Character Growth Report** of the same student and academic term exists
  and is not cancelled.

## Additional Fields

- **Show Character Section** (Report Card Type): Check it to show the character section
  on the report cards of the type. Default: unchecked.
- **Character Growth Report** (Report Card, **Character** tab): The growth report of the
  student for the academic term of the report card. Filled automatically with the latest
  report that is not cancelled, and editable while the report card is **Draft**. Saving
  is rejected when the report belongs to another student or academic term.

## Modified Flow

- Anchor: after Flow step 4 of the base `01-create` instruction (Click **Save**), a
  **Character** tab appears next to **Extracurricular** on a report card whose type
  shows the character section.
  1. Open the **Character** tab.
  2. Read the **Character Growth Report** field and the **Growth Narrative** list: one
     line per pillar with its **Level**, **Narrative** and **Next Step**.
  3. When the growth report is per indicator, the **Indicators** list below shows the
     **Construct**, **Indicator** and **Level** of each line.

## Additional Post-Condition

- When the report card is confirmed, a **Draft** growth report that is linked to it is
  confirmed together with it, as the same user.
- When the last approver approves the report card, the linked growth report that waits
  for approval is approved together with it, but only when the same user is also an
  approver of the growth report. Otherwise it keeps waiting for its own approvers.
- A report card whose type does not show the character section has no **Character** tab
  and no linked growth report.
