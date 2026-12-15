from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    lab_project_code = fields.Char(
        string='Mã dự án nội bộ',
        copy=False,
        index=True,
        help='Mã tham chiếu nội bộ liên kết đơn đặt hàng này với một dự án.',
    )
