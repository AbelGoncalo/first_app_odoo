# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    "name": "Aula 2",
    "version": "18.0.0.1.0.0",
    "category": "Marketing",
    "summary": "Aula de capacitação",
    "description": """
    Aula ensina a criar um app.
    """,
    "depends": [],
    "data": [],
    "installable": True,
    "auto_install":False,
    "post_init_hook": "create_check_sequence_on_bank_journals",
    "license": "LGPL-3",
}
