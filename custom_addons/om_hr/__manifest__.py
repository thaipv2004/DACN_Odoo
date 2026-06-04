{
    "name": "OM Human Resources",
    "author": "Pham Van Thai",
    "license": "LGPL-3",
    "version": "17.0.1.0",
    "depends": [
        'base',
        'mail',
        'web',
    ],
    "data": [
        "data/group_data.xml",
        "security/ir.model.access.csv",
        "data/department_data.xml",
        "data/job_data.xml",
        "views/department_views.xml",
        "views/job_views.xml",
        "views/employee_views.xml",
        "views/leave_request_views.xml",
        "views/attendance_views.xml",
        "views/menu.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "om_hr/static/src/css/hr.css",
        ],
    },
    "installable": True,
    "auto_install": False,
}
