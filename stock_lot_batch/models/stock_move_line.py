# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import logging

from odoo import _, api, fields, models

_logger = logging.getLogger(__name__)


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    # Not "batch_id": Odoo already uses that name for batch transfers.
    lot_batch_id = fields.Many2one(
        related='lot_id.lot_batch_id', string='Lot Batch', store=True, index=True)
