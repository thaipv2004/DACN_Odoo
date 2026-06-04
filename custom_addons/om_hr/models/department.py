from odoo import models, fields, api


class Department(models.Model):
    _name = 'om.department'
    _description = 'Phòng Ban'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char('Tên Phòng Ban', required=True)
    manager_id = fields.Many2one('om.employee', 'Trưởng Phòng', help='Trưởng phòng ban')
    company_id = fields.Many2one('res.company', 'Công Ty', default=lambda self: self.env.company)
    active = fields.Boolean('Hoạt Động', default=True)
    color = fields.Integer('Màu Sắc', default=0)
    
    employee_ids = fields.One2many('om.employee', 'department_id', 'Nhân Viên')
    employee_count = fields.Integer('Tổng Nhân Viên', compute='_compute_employee_count')

    @api.depends('employee_ids')
    def _compute_employee_count(self):
        for rec in self:
            rec.employee_count = len(rec.employee_ids)

    _sql_constraints = [
        ('name_company_unique', 'unique(name, company_id)', 'Tên phòng ban phải duy nhất trong công ty!')
    ]
