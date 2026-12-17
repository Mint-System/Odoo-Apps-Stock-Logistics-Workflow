# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import logging

from odoo import _, api, fields, models

_logger = logging.getLogger(__name__)


class StockLotBatch(models.Model):
    _name = 'stock.lot.batch'
    _description = 'Stock Lot Batch'
    _inherit = ['mail.thread']
    _order = 'id desc'

    name = fields.Char('Batch', required=True, readonly=True, index='trigram')
    product_tmpl_id = fields.Many2one(
        'product.template', 'Product', required=True, readonly=True,
        index=True, ondelete='restrict')
    uom_id = fields.Many2one(related='product_tmpl_id.uom_id')
    lot_ids = fields.One2many('stock.lot', 'lot_batch_id', 'Lots', readonly=True)
    supplier_batch = fields.Char('Supplier Batch Number', tracking=True)
    note = fields.Html('Notes')
    quantity = fields.Float(
        'On Hand', compute='_compute_quantity', digits='Product Unit')

    _name_product_uniq = models.Constraint(
        'unique(name, product_tmpl_id)',
        'This batch already exists for this product.',
    )

    @api.depends('lot_ids.quant_ids.quantity', 'lot_ids.quant_ids.location_id')
    def _compute_quantity(self):
        quantities = dict(self.env['stock.quant']._read_group(
            [('lot_batch_id', 'in', self.ids), ('location_id.usage', '=', 'internal')],
            ['lot_batch_id'], ['quantity:sum'],
        ))
        for batch in self:
            batch.quantity = quantities.get(batch, 0.0)

    def action_view_stock(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': self.env._('Stock of %s', self.name),
            'res_model': 'stock.quant',
            'view_mode': 'list',
            'views': [(self.env.ref('stock.view_stock_quant_tree_simple').id, 'list')],
            'domain': [
                ('lot_batch_id', '=', self.id),
                ('location_id.usage', '=', 'internal'),
            ],
            'context': {'create': False, 'edit': False},
        }

    def action_view_deliveries(self):
        """All done deliveries of this batch, e.g. for a recall."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': self.env._('Deliveries of %s', self.name),
            'res_model': 'stock.move.line',
            'view_mode': 'list,form',
            'domain': [
                ('lot_batch_id', '=', self.id),
                ('state', '=', 'done'),
                ('location_dest_id.usage', '=', 'customer'),
            ],
            'context': {'create': False},
        }
