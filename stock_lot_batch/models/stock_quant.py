# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import logging

from odoo import _, api, fields, models

_logger = logging.getLogger(__name__)


class StockQuant(models.Model):
    _inherit = 'stock.quant'

    lot_batch_id = fields.Many2one(
        related='lot_id.lot_batch_id', string='Batch', store=True, index=True)
