# -*- coding: utf-8 -*-
{
    'name': "Prevent Duplicate Vendor Bills",
    'version' : '20.0.1.0.0',
    'depends' : ['base','purchase'],
    'summary' : 'Will Prevent duplicate vendor bills considering different factors',
    'author' : 'Taarzan',
    'category' : 'Purchase',
    'website': 'https://www.cybrosys.com/',
    'license': 'LGPL-3',
    'sequence': 2,
    'installable' : True,
    'description' : "Prevent duplicate vendor bills considering vendor, vendor ref and total in posted/draft",
    'data' : [
        'security/ir.access.csv',
    ],
}