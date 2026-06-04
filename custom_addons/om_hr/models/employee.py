from odoo import models, fields, api
from datetime import datetime


class Employee(models.Model):
    _name = 'om.employee'
    _description = 'Nhân Viên'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Thông tin cá nhân
    name = fields.Char('Họ Tên', required=True)
    email = fields.Char('Email', required=True)
    phone = fields.Char('Điện Thoại')
    mobile = fields.Char('Di Động')
    identification_id = fields.Char('Số CMND/Hộ Chiếu')
    date_of_birth = fields.Date('Ngày Sinh')
    gender = fields.Selection([
        ('male', 'Nam'),
        ('female', 'Nữ'),
        ('other', 'Khác')
    ], 'Giới Tính')
    marital_status = fields.Selection([
        ('single', 'Độc Thân'),
        ('married', 'Đã Kết Hôn'),
        ('divorced', 'Ly Hôn'),
        ('widowed', 'Góa Phụ')
    ], 'Tình Trạng Hôn Nhân')

    # Thông tin công việc
    job_id = fields.Many2one('om.job', 'Chức Danh', required=True)
    department_id = fields.Many2one('om.department', 'Phòng Ban', required=True)
    manager_id = fields.Many2one('om.employee', 'Trưởng Phòng')
    
    # Thông tin làm việc
    employee_code = fields.Char('Mã Nhân Viên', readonly=True)
    join_date = fields.Date('Ngày Vào Làm', required=True)
    resignation_date = fields.Date('Ngày Từ Chức')
    status = fields.Selection([
        ('active', 'Đang Làm Việc'),
        ('inactive', 'Không Hoạt Động'),
        ('resigned', 'Đã Từ Chức'),
        ('on_leave', 'Đang Nghỉ Phép')
    ], 'Trạng Thái', default='active', tracking=True)
    
    # Thông tin lương
    basic_salary = fields.Float('Lương Cơ Bản')
    hourly_rate = fields.Float('Lương Theo Giờ')
    
    # Tài khoản người dùng
    user_id = fields.Many2one('res.users', 'Tài Khoản')
    
    # Địa chỉ
    street = fields.Char('Đường')
    city = fields.Char('Thành Phố')
    country_id = fields.Many2one('res.country', 'Quốc Gia')
    zip = fields.Char('Mã Bưu Chính')
    
    # Quan hệ
    leave_ids = fields.One2many('om.leave.request', 'employee_id', 'Đơn Nghỉ Phép')
    attendance_ids = fields.One2many('om.attendance', 'employee_id', 'Chấm Công')
    
    active = fields.Boolean('Hoạt Động', default=True)
    company_id = fields.Many2one('res.company', 'Công Ty', default=lambda self: self.env.company)

    @api.model
    def create(self, vals):
        if not vals.get('employee_code'):
            vals['employee_code'] = self.env['ir.sequence'].next_by_code('om.employee.sequence') or 'EMP000'
        return super().create(vals)

    def name_get(self):
        result = []
        for rec in self:
            result.append((rec.id, f"{rec.employee_code} - {rec.name}"))
        return result

    _sql_constraints = [
        ('employee_code_unique', 'unique(employee_code, company_id)', 'Mã nhân viên phải duy nhất trong công ty!'),
        ('email_unique', 'unique(email)', 'Email phải duy nhất!'),
    ]
