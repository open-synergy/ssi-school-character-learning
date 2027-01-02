// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_school_academic_character.school_character_narrative_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // Shared Flow 1 -- open the menu of the leaf: app root > section > leaf.
    function openList(sectionXmlid, sectionName, leafName, leafXmlid, title) {
        return [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the School app",
                trigger: '.o_app[data-menu-xmlid="ssi_school.menu_school_root"]',
            },
            {
                content: "Open the " + sectionName + " menu",
                trigger: '.o_menu_sections [data-menu-xmlid="' + sectionXmlid + '"]',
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

    function openPeriodList() {
        return openList(
            "ssi_school.menu_school_configuration",
            "Configuration",
            "Character Narrative Periods",
            "ssi_school_academic_character.school_character_narrative_period_menu",
            "Character Narrative Periods"
        );
    }

    function openNarrativeList() {
        return openList(
            "ssi_school.menu_school_classroom",
            "Classroom",
            "Character Narratives (KPIL)",
            "ssi_school_academic_character.school_character_narrative_menu",
            "Character Narratives (KPIL)"
        );
    }

    function openRecapList() {
        return openList(
            "ssi_school.menu_school_classroom",
            "Classroom",
            "Character Narrative Recap",
            "ssi_school_academic_character.school_character_narrative_recap_menu",
            "Character Narrative Recap"
        );
    }

    function openJournalList() {
        return openList(
            "ssi_school.menu_school_classroom",
            "Classroom",
            "Assessment Journals",
            "ssi_school_academic.school_assessment_journal_menu",
            "Assessment Journals"
        );
    }

    // Each scenario owns one record with a unique text, so the row is
    // unique in the list.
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

    function pickMany2one(fieldName, text) {
        return [
            {
                content: "Type the " + fieldName,
                trigger: ".o_field_many2one[name='" + fieldName + "'] input",
                run: "text " + text,
            },
            {
                content: "Pick the " + fieldName + " from the dropdown",
                trigger:
                    ".ui-autocomplete .ui-menu-item:not(.o_m2o_dropdown_option) a:contains(" +
                    text +
                    ")",
                in_modal: false,
            },
        ];
    }

    function confirmDialog() {
        return [
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
        ];
    }

    // Click a statusbar button, confirm the dialog, wait for the status.
    function clickWorkflowButton(buttonName, status) {
        return [].concat(
            [
                {
                    content: "Click the " + buttonName + " button",
                    trigger: ".o_statusbar_buttons button[name='" + buttonName + "']",
                    extra_trigger: ".o_form_view",
                },
            ],
            confirmDialog(),
            [
                {
                    content: "Status is " + status,
                    trigger:
                        ".o_statusbar_status .o_arrow_button[data-value='" +
                        status +
                        "'].btn-primary",
                    extra_trigger: "body:not(:has(.modal))",
                    run: function () {
                        // Assertion only; do not trigger the default click.
                    },
                },
            ]
        );
    }

    // Save inside a dialog: the label is "Save" for an existing record and
    // "Save & Close" for a new one, so accept both.
    function clickDialogSaveStep(content) {
        return {
            content: content,
            trigger: ".modal-footer button.btn-primary",
            run: function () {
                var $btn = $(".modal:visible")
                    .last()
                    .find(".modal-footer button.btn-primary")
                    .filter(function () {
                        var t = $(this).text().trim();
                        return t === "Save & Close" || t === "Save";
                    });
                $btn[0].click();
            },
        };
    }

    function assertStep(content, trigger, extraTrigger) {
        var step = {
            content: content,
            trigger: trigger,
            run: function () {
                // Assertion only; do not trigger the default click.
            },
        };
        if (extraTrigger) {
            step.extra_trigger = extraTrigger;
        }
        return step;
    }

    // IK: docs/school_character_narrative_period/01-create.md
    tour.register(
        "ssi_school_academic_character_school_character_narrative_period_create",
        {test: true, url: "/web"},
        [].concat(
            openPeriodList(),
            [
                {
                    content: "Click New",
                    trigger: ".o_list_button_add",
                    extra_trigger: ".o_list_view",
                },
                assertStep("Form is open in edit mode", ".o_form_view.o_form_editable"),
                {
                    content: "Type the Name",
                    trigger: ".o_field_widget[name='name']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text TOUR SCN PERIOD NEW",
                },
                {
                    content: "Type the Code",
                    trigger: ".o_field_widget[name='code']",
                    run: "text TOURSCNNEW",
                },
                {
                    content: "Open the Period tab",
                    trigger: ".o_notebook .nav-link:contains(Period)",
                },
            ],
            pickMany2one("school_id", "TOUR SCN School"),
            pickMany2one("academic_year_id", "TOUR SCN Year"),
            [
                {
                    content: "Type the Start Date",
                    trigger: ".o_field_widget[name='date_start'] input",
                    run: "text 03/01/2024",
                },
                {
                    content: "Type the End Date",
                    trigger: ".o_field_widget[name='date_end'] input",
                    run: "text 03/31/2024",
                },
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },
                assertStep("Record is saved", ".o_form_view.o_form_readonly"),
                // Post-Condition: the saved period shows its name.
                assertStep(
                    "The period is created",
                    ".o_form_view .o_field_widget[name='name']:contains(TOUR SCN PERIOD NEW)",
                    ".o_form_view.o_form_readonly"
                ),
            ]
        )
    );

    // IK: docs/school_character_narrative_period/02-edit.md
    tour.register(
        "ssi_school_academic_character_school_character_narrative_period_edit",
        {test: true, url: "/web"},
        [].concat(openPeriodList(), openRecord("TOUR SCN EDIT"), [
            {
                content: "Click the Edit button",
                trigger: ".o_form_button_edit",
            },
            assertStep("Form is now editable", ".o_form_view.o_form_editable"),
            {
                content: "Open the Period tab",
                trigger: ".o_notebook .nav-link:contains(Period)",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "Type the new End Date",
                trigger: ".o_field_widget[name='date_end'] input",
                run: "text 04/20/2025",
            },
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },
            // Post-Condition: the new date is shown on the saved record.
            assertStep(
                "The End Date is updated",
                ".o_field_widget[name='date_end']:contains(04/20/2025)",
                ".o_form_view.o_form_readonly"
            ),
        ])
    );

    // IK: docs/school_character_narrative_period/03-delete.md
    tour.register(
        "ssi_school_academic_character_school_character_narrative_period_delete",
        {test: true, url: "/web"},
        [].concat(openPeriodList(), [
            {
                content: "Select the period",
                trigger:
                    ".o_data_row:contains(TOUR SCN DELETE) .o_list_record_selector input",
            },
            {
                content: "Open the Action menu",
                trigger: ".o_cp_action_menus button:contains(Action)",
            },
            {
                content: "Click Delete",
                trigger: ".o_cp_action_menus .o_menu_item a:contains(Delete)",
            },
            {
                content: "Confirm the deletion",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            // Post-Condition: the row is gone.
            assertStep(
                "The period is removed from the list",
                ".o_list_view",
                "body:not(:has(.modal)):not(:has(.o_data_row:contains(TOUR SCN DELETE)))"
            ),
        ])
    );

    // IK: docs/school_character_narrative/01-create.md
    tour.register(
        "ssi_school_academic_character_school_character_narrative_create",
        {test: true, url: "/web"},
        [].concat(
            openNarrativeList(),
            [
                {
                    content: "Click New",
                    trigger: ".o_list_button_add",
                    extra_trigger: ".o_list_view",
                },
                assertStep("Form is open in edit mode", ".o_form_view.o_form_editable"),
            ],
            pickMany2one("homeroom_id", "TOUR-SCN-HR-001"),
            [
                // The Grade Class is filled from the Homeroom, so wait for it
                // before choosing the period of the school.
                assertStep(
                    "The Grade Class follows the Homeroom",
                    ".o_field_widget[name='grade_class_id']:contains(TOUR SCN Class)"
                ),
            ],
            pickMany2one("period_id", "TOUR SCN NP-CREATE"),
            [
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },
                assertStep("Record is saved", ".o_form_view.o_form_readonly"),
                assertStep(
                    "Status is Draft",
                    ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary"
                ),
            ]
        )
    );

    // IK: docs/school_character_narrative/02-generate-lines.md
    tour.register(
        "ssi_school_academic_character_school_character_narrative_generate_lines",
        {test: true, url: "/web"},
        [].concat(openNarrativeList(), openRecord("TOUR SCN NP-GENERATE"), [
            {
                content: "Click the Generate Narrative Lines button",
                trigger: ".o_statusbar_buttons button[name='action_generate_lines']",
                extra_trigger: ".o_form_view",
            },
            // Post-Condition: the fixture narrative starts without lines, so
            // a row can only appear once the generation ran.
            assertStep(
                "A line is listed for the student",
                ".o_field_one2many[name='line_ids'] .o_data_row:contains(TOUR SCN Student)"
            ),
        ])
    );

    // IK: docs/school_character_narrative/03-confirm.md
    tour.register(
        "ssi_school_academic_character_school_character_narrative_confirm",
        {test: true, url: "/web"},
        [].concat(
            openNarrativeList(),
            openRecord("TOUR SCN NP-CONFIRM"),
            clickWorkflowButton("action_confirm", "confirm")
        )
    );

    // IK: docs/school_character_narrative/04-review-and-approve.md
    tour.register(
        "ssi_school_academic_character_school_character_narrative_review_and_approve",
        {test: true, url: "/web"},
        [].concat(
            openNarrativeList(),
            openRecord("TOUR SCN NP-APPROVE"),
            [
                {
                    content: "Click the Edit button",
                    trigger: ".o_form_button_edit",
                },
                assertStep("Form is now editable", ".o_form_view.o_form_editable"),
                {
                    content: "Click the line of the student",
                    trigger:
                        ".o_field_one2many[name='line_ids'] .o_data_row:contains(TOUR SCN Student) .o_data_cell:first",
                    extra_trigger: ".o_form_view.o_form_editable",
                },
                {
                    content: "Set the Review Result",
                    trigger: "select.o_field_widget[name='review_result']",
                    run: "text Appropriate",
                },
                clickDialogSaveStep("Save the line"),
            ],
            clickWorkflowButton("action_approve_approval", "done")
        )
    );

    // IK: docs/school_character_narrative/05-reject.md
    tour.register(
        "ssi_school_academic_character_school_character_narrative_reject",
        {test: true, url: "/web"},
        [].concat(
            openNarrativeList(),
            openRecord("TOUR SCN NP-REJECT"),
            clickWorkflowButton("action_reject_approval", "reject")
        )
    );

    // IK: docs/school_character_narrative/06-cancel.md
    tour.register(
        "ssi_school_academic_character_school_character_narrative_cancel",
        {test: true, url: "/web"},
        [].concat(
            openNarrativeList(),
            openRecord("TOUR SCN NP-CANCEL"),
            [
                // The Cancel button is a `type="action"` button, so its
                // `name` is a numeric action id; target it by label.
                {
                    content: "Click the Cancel button",
                    trigger: ".o_statusbar_buttons button:enabled:contains('Cancel')",
                    extra_trigger: ".o_form_view",
                },
                {
                    // 14.0: do NOT prefix the trigger with `.modal`.
                    content: "Select the Cancellation Reason",
                    trigger:
                        ".o_field_widget[name='cancel_reason_id'] .o_radio_item:contains(TOUR SCN Cancel Reason) input",
                    in_modal: true,
                },
                {
                    content: "Confirm the wizard",
                    trigger: ".modal-footer button[name='action_confirm']",
                },
            ],
            confirmDialog(),
            [
                assertStep(
                    "Status is Cancelled",
                    ".o_statusbar_status .o_arrow_button[data-value='cancel'].btn-primary",
                    "body:not(:has(.modal))"
                ),
            ]
        )
    );

    // IK: docs/school_character_narrative/07-restart.md
    tour.register(
        "ssi_school_academic_character_school_character_narrative_restart",
        {test: true, url: "/web"},
        [].concat(
            openNarrativeList(),
            openRecord("TOUR SCN NP-RESTART"),
            clickWorkflowButton("action_restart", "draft")
        )
    );

    // IK: docs/school_character_narrative/08-print.md
    // The PDF download has no DOM signal that it finished, so the tour stops
    // at the Character Narrative entry of the Print menu instead of
    // clicking it.
    tour.register(
        "ssi_school_academic_character_school_character_narrative_print",
        {test: true, url: "/web"},
        [].concat(openNarrativeList(), openRecord("TOUR SCN NP-PRINT"), [
            {
                content: "Open the Print menu",
                trigger: ".o_cp_action_menus button:contains(Print)",
                extra_trigger: ".o_form_view",
            },
            assertStep(
                "The Character Narrative report is offered",
                ".o_cp_action_menus .o_menu_item a:contains(Character Narrative)"
            ),
        ])
    );

    // IK: docs/school_character_narrative_recap/01-view-recap.md
    tour.register(
        "ssi_school_academic_character_school_character_narrative_recap_view_recap",
        {test: true, url: "/web"},
        [].concat(openRecapList(), [
            // Post-Condition: the fixture narrative appears as a group of its
            // period, because the list opens grouped by Period.
            assertStep(
                "The fixture period is listed as a group",
                ".o_list_view .o_group_header:contains(TOUR SCN NP-RECAP)"
            ),
        ])
    );

    // IK: docs/school_assessment_journal/08-read-previous-narrative-plan.md
    tour.register(
        "ssi_school_academic_character_school_assessment_journal_read_previous_narrative_plan",
        {test: true, url: "/web"},
        [].concat(openJournalList(), openRecord("TOUR SCN BANNER"), [
            // Post-Condition: the banner lists the next step of the student.
            assertStep(
                "The banner shows the next step of the student",
                ".o_form_view .alert-info:contains(Bani: TOUR SCN banner step)"
            ),
        ])
    );
});
