// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define(
    "ssi_school_academic_character.school_homeroom_character_narrative_matrix_tour",
    function (require) {
        "use strict";

        var tour = require("web_tour.tour");

        var MATRIX = ".o_school_character_narrative_matrix";

        // IK: docs/school_homeroom/19-view-character-narrative-matrix.md
        tour.register(
            "ssi_school_academic_character_school_homeroom_view_character_narrative_matrix",
            {test: true, url: "/web"},
            [
                // Flow 1 -- open the Homerooms menu: app root > section > leaf.
                tour.stepUtils.showAppsMenuItem(),
                {
                    content: "Open the School app",
                    trigger: '.o_app[data-menu-xmlid="ssi_school.menu_school_root"]',
                },
                {
                    content: "Open the Student Activity menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_school.menu_school_student_activity"]',
                },
                {
                    content: "Open the Homerooms menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_school.school_homeroom_menu"]',
                },
                {
                    // Gate: wait for the TARGET action to be mounted.
                    content: "Homerooms list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Homerooms)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only; do not trigger the default click.
                    },
                },
                // Flow 2 -- open the homeroom of the fixture.
                {
                    content: "Open the homeroom",
                    trigger: ".o_data_row:contains(TOUR-SHM-HR-001) .o_data_cell:first",
                },
                // Flow 3 -- click the smart button.
                {
                    content: "Click the Character Matrix smart button",
                    trigger:
                        ".o_form_view .oe_button_box button[name='action_view_character_narrative_matrix']",
                    extra_trigger: ".o_form_view.o_form_readonly",
                },
                // Flow 4 + Post-Condition -- the matrix lists the periods in
                // chronological order. P2 was created before P1, so the order
                // of the ids is not the order of the columns.
                {
                    content: "The columns of the periods follow their dates",
                    trigger:
                        MATRIX + " th:contains(TOUR SHM P1) + th:contains(TOUR SHM P2)",
                    run: function () {
                        // Assertion only; do not trigger the default click.
                    },
                },
                {
                    content: "The student of the homeroom has a row",
                    trigger: MATRIX + " tr:contains(Bani)",
                    run: function () {
                        // Assertion only; do not trigger the default click.
                    },
                },
            ]
        );
    }
);
