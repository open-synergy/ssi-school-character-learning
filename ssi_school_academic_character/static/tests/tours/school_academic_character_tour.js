// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_school_academic_character.school_academic_character_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // Shared Flow 1 -- open the School > Classroom > <leaf> menu.
    function openList(leafName, leafXmlid, title) {
        return [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the School app",
                trigger: '.o_app[data-menu-xmlid="ssi_school.menu_school_root"]',
            },
            {
                content: "Open the Classroom menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_school.menu_school_classroom"]',
            },
            {
                content: "Open the " + leafName + " menu",
                trigger: '.o_menu_sections [data-menu-xmlid="' + leafXmlid + '"]',
            },
            {
                // Gate: wait for the TARGET action to be mounted.
                content: leafName + " list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(" + title + ")",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click.
                },
            },
        ];
    }

    function openRecord(searchText) {
        return [
            {
                content: "Open the record",
                trigger: ".o_data_row:contains(" + searchText + ") .o_data_cell:first",
            },
            {
                content: "Form is open",
                trigger: ".o_form_view",
                extra_trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only; do not trigger the default click.
                },
            },
        ];
    }

    // IK: docs/school_report_card/12-review-character-section.md
    tour.register(
        "ssi_school_academic_character_school_report_card_review_character_section",
        {test: true, url: "/web"},
        [].concat(
            openList(
                "Report Cards",
                "ssi_school_academic.school_report_card_menu",
                "Report Cards"
            ),
            openRecord("TOUR SAC Student"),
            [
                {
                    content: "Open the Character tab",
                    trigger: ".o_notebook .nav-link:contains(Character)",
                    extra_trigger: ".o_form_view",
                },
                {
                    // Post-Condition: the narrative of the growth report is
                    // listed, which is only possible once the report is linked.
                    content: "The growth narrative of the linked report is listed",
                    trigger:
                        ".o_field_one2many[name='growth_report_line_ids'] .o_data_row:contains(TOUR SAC Growth Narrative)",
                    run: function () {
                        // Assertion only; do not trigger the default click.
                    },
                },
            ]
        )
    );

    // IK: docs/school_assessment_journal/07-tag-character-indicators.md
    tour.register(
        "ssi_school_academic_character_school_assessment_journal_tag_character_indicators",
        {test: true, url: "/web"},
        [].concat(
            openList(
                "Assessment Journals",
                "ssi_school_academic.school_assessment_journal_menu",
                "Assessment Journals"
            ),
            openRecord("TOUR SAC TAG"),
            [
                {
                    content: "Click the Edit button",
                    trigger: ".o_form_button_edit",
                },
                {
                    content: "Form is now editable",
                    trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        // Assertion only; let the edit-mode re-render settle.
                    },
                },
                {
                    content: "Click the line of the student",
                    trigger:
                        ".o_field_one2many[name='line_ids'] .o_data_row:contains(TOUR SAC Student) .o_data_cell:first",
                    extra_trigger: ".o_form_view.o_form_editable",
                },
                {
                    content: "Type the Character Indicator",
                    trigger:
                        ".o_selected_row .o_field_many2manytags[name='character_indicator_ids'] input",
                    run: "text TOUR SAC Indicator",
                },
                {
                    content: "Pick the Character Indicator from the dropdown",
                    trigger:
                        ".ui-autocomplete .ui-menu-item:not(.o_m2o_dropdown_option) a:contains(TOUR SAC Indicator)",
                    in_modal: false,
                },
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },
                {
                    // Post-Condition: the tag stays on the saved line.
                    content: "The line shows the Character Indicator tag",
                    trigger:
                        ".o_field_one2many[name='line_ids'] .o_data_row:contains(TOUR SAC Student) .o_field_many2manytags .badge:contains(TOUR SAC Indicator)",
                    extra_trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only; do not trigger the default click.
                    },
                },
            ]
        )
    );
});
