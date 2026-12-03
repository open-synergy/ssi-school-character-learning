// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define(
    "ssi_school_character_operating_unit.school_character_profile_tour",
    function (require) {
        "use strict";

        var tour = require("web_tour.tour");

        // IK: docs/school_character_profile/01-create.md (E1 delta --
        // Additional Fields). Navigation (open menu -> New) is taken from
        // the base IK ssi_school_character/docs/school_character_profile/
        // 01-create.md Flow steps 1-2 -- see skill odoo-development-ui-test,
        // scope-and-boundaries.md §1 ("tour extension = base IK ∪ delta
        // IK"). The delta assertion: the Operating Unit field is visible
        // on the create form for a user in the multi operating unit group.
        // The tour stops there (E1 delta-only).
        tour.register(
            "ssi_school_character_operating_unit_profile_create",
            {
                test: true,
                url: "/web",
            },
            [
                // ── Base Flow 1 — Open School > Configuration >
                // Character Learning > Character Profiles.
                tour.stepUtils.showAppsMenuItem(),
                {
                    content: "Open the School app",
                    trigger: '.o_app[data-menu-xmlid="ssi_school.menu_school_root"]',
                },
                {
                    content: "Open the Configuration menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_school.menu_school_configuration"]',
                },
                {
                    content: "Open the Character Profiles menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_school_character.school_character_profile_menu"]',
                },
                {
                    content: "Character Profiles list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Character Profiles)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only; do not trigger the default click.
                        return true;
                    },
                },

                // ── Base Flow 2 — Click the New button. (14.0: "Create")
                {
                    content: "Click New",
                    trigger: ".o_list_button_add",
                    extra_trigger: ".o_list_view",
                },
                {
                    content: "Form is open in edit mode",
                    trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        // Assertion only; do not trigger the default click.
                        return true;
                    },
                },

                // ── Delta assertion — the Operating Unit field is visible
                // on the create form for a user in the multi operating
                // unit group. The tour stops here (E1 delta-only).
                {
                    content: "Operating Unit field is visible on the form",
                    trigger:
                        ".o_form_view.o_form_editable .o_field_widget[name='operating_unit_ids']",
                    run: function () {
                        // Assertion only; do not trigger the default click.
                        return true;
                    },
                },
            ]
        );
    }
);
