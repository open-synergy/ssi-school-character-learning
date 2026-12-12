# Edit Character Growth Report

> **Module:** `ssi_school_character_growth_report`\
> **Model:** `school_character_growth_report`\
> **Menu:** School ‣ Character Learning ‣ Growth Report ‣ Character Growth Reports\
> **Actor:** Character Growth Report User\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Access:** User is in group **Character Growth Report User**.

## Flow

1. Open the **School ‣ Character Learning ‣ Growth Report ‣ Character Growth Reports**
   menu.
2. Find and open the record to edit.
3. Change the required fields.
4. Add, edit, or remove lines on the **Growth Lines** tab as needed.
5. Optionally, to record occurrence per indicator, set **Line Granularity** to **Per
   Indicator** and fill in **Character Curriculum** and **Occurrence Scale** (see
   `13-generate-indicator-lines`).
6. Click **Save**.

## Post-Condition

- The record is updated with the new values.
