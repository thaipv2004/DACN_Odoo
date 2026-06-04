from odoo import models, fields, api
from odoo.exceptions import ValidationError


class LeaveRequest(models.Model):
    _name = 'om.leave.request'
    _description = 'Đơn Nghỉ Phép'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'start_date desc'

    employee_id = fields.Many2one('om.employee', 'Nhân Viên', required=True, readonly=True)
    leave_type = fields.Selection([
        ('annual', 'Phép Năm'),
        ('sick', 'Phép Ốm'),
        ('personal', 'Phép Cá Nhân'),
        ('maternity', 'Phép Sinh Con'),
        ('unpaid', 'Phép Không Lương'),
        ('other', 'Khác')
    ], 'Loại Phép', required=True, tracking=True)
    
    start_date = fields.Date('Ngày Bắt Đầu', required=True)
    end_date = fields.Date('Ngày Kết Thúc', required=True)
    number_of_days = fields.Float('Số Ngày Nghỉ', compute='_compute_number_of_days', store=True)
    
    reason = fields.Text('Lý Do')
    state = fields.Selection([
        ('draft', 'Nháp'),
        ('submitted', 'Đã Gửi'),
        ('approved', 'Đã Duyệt'),
        ('rejected', 'Bị Từ Chối'),
        ('cancelled', 'Đã Hủy')
    ], 'Trạng Thái', default='draft', tracking=True)
    
    approver_id = fields.Many2one('om.employee', 'Người Duyệt')
    approval_date = fields.Date('Ngày Duyệt')
    rejection_reason = fields.Text('Lý Do Từ Chối')
    
    active = fields.Boolean('Hoạt Động', default=True)
    company_id = fields.Many2one('res.company', 'Công Ty', default=lambda self: self.env.company)

    @api.depends('start_date', 'end_date')
    def _compute_number_of_days(self):
        for rec in self:
            if rec.start_date and rec.end_date:
                delta = rec.end_date - rec.start_date
                rec.number_of_days = delta.days + 1
            else:
                rec.number_of_days = 0

    @api.constrains('start_date', 'end_date')
    def _check_dates(self):
        for rec in self:
            if rec.end_date < rec.start_date:
                raise ValidationError('Ngày kết thúc phải sau ngày bắt đầu!')

    def action_submit(self):
        self.write({'state': 'submitted'})

    def action_approve(self):
        self.write({
            'state': 'approved',
            'approver_id': self.env.user.employee_id.id,
            'approval_date': fields.Date.today()
        })

    def action_reject(self):
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'om.leave.request',
            'view_mode': 'form',
            'res_id': self.id,
            'target': 'new',
        }

    def action_cancel(self):
        self.write({'state': 'cancelled'})
