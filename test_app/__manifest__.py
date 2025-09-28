{
    'name': "Test App",
    'author': "Michael Aziz",
    'category': '',
    'version': '0.1',

    'depends': ['base',
                'contacts'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/base_menu.xml',
        'views/visit_view.xml',
    ],
    'application': True,
}

