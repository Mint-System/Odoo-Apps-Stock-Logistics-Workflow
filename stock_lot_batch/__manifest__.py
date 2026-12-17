# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Stock Lot Batch",
    "summary": """
        Group the lots of product variants into one batch.
    """,
    "author": "Mint System GmbH",
    "website": "https://www.mint-system.ch/",
    "category": "Repository",
    "development_status": "Production/Stable",
    "version": "20.0.1.0.0",
    "license": "AGPL-3",
    "depends": ["stock"],
    'data': [
        'security/ir.access.csv',
        'views/stock_lot_batch.xml',
        'views/stock_lot.xml',
        'views/stock_quant.xml',
        'views/stock_move_line.xml'
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
    "images": ["images/screen.png"],

}
