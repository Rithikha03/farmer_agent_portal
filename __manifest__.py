# -*- coding: utf-8 -*-
{
    'name': "farmer_agent_portal",

    'summary': "Short (1 phrase/line) summary of the module's purpose",

    'description': """
Long description of module's purpose
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base',
                'g2p_agent_portal_base',
                'g2p_registration_portal_base',
                'g2p_farmer_registry',
                ],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/custom_about_us.xml',
        'views/custom_base.xml',
        'views/custom_contact_us.xml',
        'views/custom_other.xml',
        'views/custom_profile.xml',
        'views/custom_login.xml',
        'views/custom_individual_list.xml',
        'views/templates.xml',
    ],
'assets': {
        'web.assets_frontend': [
            'farmer_agent_portal/static/src/js/individual_form.js',
        ],
    },
     'installable': True,
    'application': False,
    'auto_install': False,
}

