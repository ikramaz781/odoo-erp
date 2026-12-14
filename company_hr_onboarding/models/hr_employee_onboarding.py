from odoo import fields, models


class HrEmployeeOnboarding(models.Model):
    _name = 'hr.employee.onboarding'
    _description = 'Employee Onboarding Step'
    _order = 'id'

    employee_id = fields.Many2one('hr.employee', required=True, ondelete='cascade')
    step_id = fields.Many2one('hr.onboarding.step', string='Step', required=True)
    done = fields.Boolean()