{
    'name':'Product Management',
    'sequence':1,
    'application':True,
    'depends': ['base', 'sale_management','product','website'],
    'data': [
        'security/ir.model.access.csv',
        'reports/report.xml',
        'reports/wizard_report.xml',

        'views/wizard_demo.xml',
        'views/product_view.xml',
        'views/sale_report_excel_views.xml',
        'views/product_menu.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'product_management/static/src/js/action_manager.js',
        ],
}
}