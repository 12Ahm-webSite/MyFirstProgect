{
    'name': 'Candle Shop',
    'version': '1.0',
    'summary': 'Manage candle production and raw materials',
    'description': 'Track raw materials, candle recipes, and production batches for a home-based candle business',
    'category': 'Manufacturing',
    'author': 'Your Name',
    'depends': ['base', 'sale'],
    'data': [
        'security/ir.model.access.csv',
        'views/candle_views.xml',
        'report/candle_cost_report.xml',
    ],
    'installable': True,
    'application': True,
}