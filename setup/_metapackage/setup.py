import setuptools

with open('VERSION.txt', 'r') as f:
    version = f.read().strip()

setuptools.setup(
    name="odoo14-addons-open-synergy-ssi-school-character-learning",
    description="Meta package for open-synergy-ssi-school-character-learning Odoo addons",
    version=version,
    install_requires=[
        'odoo14-addon-ssi_school_academic_character',
        'odoo14-addon-ssi_school_character',
        'odoo14-addon-ssi_school_character_activity',
        'odoo14-addon-ssi_school_character_activity_operating_unit',
        'odoo14-addon-ssi_school_character_curriculum',
        'odoo14-addon-ssi_school_character_curriculum_operating_unit',
        'odoo14-addon-ssi_school_character_evidence',
        'odoo14-addon-ssi_school_character_evidence_operating_unit',
        'odoo14-addon-ssi_school_character_growth_report',
        'odoo14-addon-ssi_school_character_growth_report_operating_unit',
        'odoo14-addon-ssi_school_character_operating_unit',
    ],
    classifiers=[
        'Programming Language :: Python',
        'Framework :: Odoo',
        'Framework :: Odoo :: 14.0',
    ]
)
