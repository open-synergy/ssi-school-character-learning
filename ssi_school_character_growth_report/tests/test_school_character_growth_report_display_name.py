# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolCharacterGrowthReportDisplayName(YamlTransactionCase):
    """Check the display name and search of both growth report lines."""

    def _create_report(self):
        """Create a draft growth report with its student and profile.

        :return: tuple of the report and the character construct
        """
        profile = self.env["school_character_profile"].create(
            {"name": "Display Name Profile", "code": "GRN-PROF"}
        )
        construct = self.env["school_character_construct"].create(
            {
                "name": "Display Name Construct",
                "code": "GRN-CON",
                "profile_id": profile.id,
            }
        )
        grade_type = self.env["school_grade_type"].create(
            {"name": "Display Name Grade Type", "code": "GRN-GT", "sequence": 10}
        )
        school = self.env["school"].create(
            {
                "name": "Display Name School",
                "code": "GRN-SCH",
                "grade_type_id": grade_type.id,
            }
        )
        contact = self.env["res.partner"].create({"name": "Display Name Contact"})
        student = self.env["school_student"].create(
            {
                "name": "Display Name Student",
                "code": "GRN-STU",
                "contact_id": contact.id,
                "school_id": school.id,
            }
        )
        report = self.env["school_character_growth_report"].create(
            {"student_id": student.id}
        )
        return report, construct

    def _assert_name_and_search(self, line, expected, term):
        """Assert the display name of a line and that it can be searched.

        :param line: growth report line or indicator line
        :param expected: expected display name
        :param term: text typed in the many2one
        :return: nothing
        """
        self.assertEqual(line.name_get(), [(line.id, expected)])
        found = [item[0] for item in line.name_search(term)]
        self.assertIn(line.id, found)
        missed = [item[0] for item in line.name_search("no such line text")]
        self.assertNotIn(line.id, missed)

    def test_growth_line_name(self):
        """Check the growth line display name and construct search.

        Pure Python for P1 (L-01): the return values of ``name_get`` and
        ``name_search`` cannot be read by a YAML step.
        """
        report, construct = self._create_report()
        line = self.env["school_character_growth_report.line"].create(
            {"report_id": report.id, "construct_id": construct.id}
        )
        expected = "%s - %s" % (report.name, construct.name)
        self._assert_name_and_search(line, expected, construct.name)

    def test_indicator_line_name(self):
        """Check the indicator line display name and indicator search.

        Pure Python for P1 (L-01): the return values of ``name_get`` and
        ``name_search`` cannot be read by a YAML step.
        """
        report, construct = self._create_report()
        indicator = self.env["school_character_indicator"].create(
            {
                "name": "Display Name Indicator",
                "code": "GRN-IND",
                "construct_id": construct.id,
            }
        )
        line = self.env["school_character_growth_report.indicator_line"].create(
            {"report_id": report.id, "indicator_id": indicator.id}
        )
        expected = "%s - %s" % (report.name, indicator.name)
        self._assert_name_and_search(line, expected, indicator.name)
