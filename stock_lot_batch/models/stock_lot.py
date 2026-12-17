# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import logging

from odoo import _, api, fields, models

_logger = logging.getLogger(__name__)


class StockLot(models.Model):
    _inherit = 'stock.lot'

    lot_batch_id = fields.Many2one(
        'stock.lot.batch', 'Batch', readonly=True, copy=False,
        index=True, ondelete='restrict')

    @api.model_create_multi
    def create(self, vals_list):
        lots = super().create(vals_list)
        lots._assign_lot_batch()
        return lots

    def write(self, vals):
        res = super().write(vals)
        if 'name' in vals or 'product_id' in vals:
            self._assign_lot_batch()
        return res

    def _assign_lot_batch(self):
        """Find or create the batch with the same name and product template.

        Products tracked by serial number do not get a batch.
        """
        def key(lot):
            return lot.name, lot.product_id.product_tmpl_id.id

        lots = self.filtered(lambda lot: lot.product_id.tracking == 'lot')
        (self - lots).filtered('lot_batch_id').lot_batch_id = False
        if not lots:
            return

        Batch = self.env['stock.lot.batch'].sudo()
        batches = Batch.search([
            ('name', 'in', lots.mapped('name')),
            ('product_tmpl_id', 'in', lots.product_id.product_tmpl_id.ids),
        ])
        batch_by_key = {(b.name, b.product_tmpl_id.id): b for b in batches}
        missing = dict.fromkeys(key(lot) for lot in lots if key(lot) not in batch_by_key)
        for batch in Batch.create([
            {'name': name, 'product_tmpl_id': tmpl_id} for name, tmpl_id in missing
        ]):
            batch_by_key[batch.name, batch.product_tmpl_id.id] = batch

        for batch_key, batch_lots in lots.grouped(key).items():
            batch_lots.lot_batch_id = batch_by_key[batch_key].id
