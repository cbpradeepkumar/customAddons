{
    'name': 'Sale Customer PO',
    'version': '19.0.1.0.0',
    'authoer' : 'Pradeepkumar - GSIT',
    'category': 'Sales/Sales',
    'summary': 'Adds a Customer PO field on sales orders and a Product Reference on order lines',
    'depends': ['sale'],
    'data': [
        'views/sale_order_views.xml',
        'report/sale_order_report.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
}
