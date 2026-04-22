{

    'name': 'Employee Loan Management',
    'application': True,
    'depends': ['base','mail','hr','product','sale'],
    'data':[
            'security/ir.model.access.csv',
            'data/ir_sequence_data.xml',
            'views/employee_loan_menus.xml',
            'views/employee_loan_views.xml',
            'views/hr_employee_views.xml',
            # 'views/employee_loan_line_views.xml'
        ]
}
