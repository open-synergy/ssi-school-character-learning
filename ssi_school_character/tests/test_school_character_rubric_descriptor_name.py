# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolCharacterRubricDescriptorName(YamlTransactionCase):
    """Display name and name search of a rubric descriptor."""

    def setUp(self):
        """Create a rubric with one descriptor on a scale level.

        :return: nothing
        """
        super().setUp()
        env = self.env
        scale = env["school_character_scale"].create(
            {"name": "Scale RDN", "code": "SCALE-RDN"}
        )
        level = env["school_character_level"].create(
            {"name": "Level Emerging RDN", "code": "LVL-RDN", "scale_id": scale.id}
        )
        construct = env["school_character_construct"].create(
            {"name": "Construct RDN", "code": "CON-RDN"}
        )
        rubric = env["school_character_rubric"].create(
            {
                "name": "Rubric Honesty RDN",
                "code": "RUB-RDN",
                "construct_id": construct.id,
                "scale_id": scale.id,
                "descriptor_ids": [(0, 0, {"level_id": level.id})],
            }
        )
        self.descriptor = rubric.descriptor_ids

    def _found_ids(self, term):
        """Return the descriptor ids found by ``name_search``.

        :param term: Text passed to ``name_search``.
        :return: List of matching record ids.
        :rtype: list[int]
        """
        return [rid for rid, _name in self.descriptor.name_search(term)]

    def test_display_name(self):
        """Check ``name_get`` shows the rubric name and the level name.

        Pure Python because of trigger ``P1`` (return value of
        ``name_get``) and limitations ``L-01`` and ``L-02``.

        :return: nothing
        """
        self.assertEqual(
            self.descriptor.name_get()[0][1],
            "Rubric Honesty RDN - Level Emerging RDN",
        )

    def test_name_search(self):
        """Check a descriptor is found by level name and not by noise.

        Pure Python because of trigger ``P1`` (return value of
        ``name_search``) and limitations ``L-01`` and ``L-02``.

        :return: nothing
        """
        self.assertIn(self.descriptor.id, self._found_ids("Level Emerging RDN"))
        self.assertFalse(self._found_ids("zzz-tak-ada"))
