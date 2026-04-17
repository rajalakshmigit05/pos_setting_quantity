{
    'name': 'Absent Management',
    'application': True,
    'depends': ['base','hr','hr_attendance','mail','calendar'],
    'data':[
                'security/ir.model.access.csv',
                'views/absent_menu.xml',
                'views/absent_views.xml',
                'data/absentee_cron.xml'

    ]
}
