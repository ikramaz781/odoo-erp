from odoo import fields, models


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    company_employee_code = fields.Char(string='Employee Code', copy=False)
    company_hire_date = fields.Date(string='Hire Date')