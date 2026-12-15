from odoo import fields, models


class HrLeave(models.Model):
    _inherit = 'hr.leave'

    leave_reason = fields.Text(string='Reason')
    manager_note = fields.Text(string='Manager Note', tracking=True)