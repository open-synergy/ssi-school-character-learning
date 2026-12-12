# Generate Indicator Lines of Character Growth Report

> **Module:** `ssi_school_character_growth_report`\
> **Model:** `school_character_growth_report`\
> **Menu:** School ‣ Character Learning ‣ Growth Report ‣ Character Growth Reports\
> **Actor:** Character Growth Report User\
> **State:** `draft` → `draft`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**, **Line Granularity** is **Per Indicator**, and
  **Character Curriculum** and **Occurrence Scale** are filled in.
- **Data:** The selected character curriculum is **Open** and its lines list at least
  one indicator.
- **Data:** The occurrence scale has at least one level.
- **Access:** User is in group **Character Growth Report User**.

## Flow

1. Open the **School ‣ Character Learning ‣ Growth Report ‣ Character Growth Reports**
   menu.
2. Find and open the record to fill in.
3. Open the **Indicator Lines** tab.
4. Click the **Generate Indicator Lines** button.
5. Review the lines that were added, grouped by construct.
6. Optionally click **Edit**, choose the **Occurrence** of each indicator, and click
   **Save**.

## Post-Condition

- The **Indicator Lines** tab lists one line per unique indicator of the character
  curriculum.
- Lines that already existed, and the occurrence already chosen on them, are kept.
- The status stays **Draft**.
