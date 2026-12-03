# Create Character Profile

> **Module:** `ssi_school_character_operating_unit`\
> **Extends:** ssi_school_character — model `school_character_profile`, aksi `01-create`

## Additional Pre-Condition

- **Access:** User is in group `Operating Unit / Multi Operating Unit`
  (`operating_unit.group_multi_operating_unit`), otherwise the field below is not shown.

## Additional Fields

On the **Profile** tab, under **Profile Configuration**, the form gains one field:

- **Operating Unit**: The operating units (branches) this Character Profile belongs to.
  Multiple units can be selected. Leave it empty for a foundation-level profile that
  applies to all units. Only visible when multiple operating units are configured
  (`operating_unit.group_multi_operating_unit`).

## Modified — Record Visibility

- Character Profiles, and the Constructs, Sub-Constructs and Indicators under them, are
  read-restricted by Operating Unit: a user only sees a profile when it has no Operating
  Unit (foundation level) or shares at least one Operating Unit with the user
  (`user.operating_unit_ids`). Constructs without a profile stay visible to everyone.
  Users in the Manager Operating Unit group
  (`operating_unit.group_manager_operating_unit`) see every profile. This is not a Flow
  step.
