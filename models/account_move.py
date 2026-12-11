# -*- coding: utf-8 -*-
from odoo import models,api
from odoo.exceptions import ValidationError


class AccountMove(models.Model):
	_inherit = 'account.move'
	
	@api.model_create_multi
	def create(self,vals_list):
		for vals in vals_list:
			order = self.env['purchase.order'].search([('name','in',vals.get('invoice_origin'))])
			if order.invoice_ids:
				total_amount = sum(order.mapped('order_line.price_subtotal'))
				for invoice in order.invoice_ids:
					if invoice.partner_id.id == vals.get('partner_id') and invoice.amount_untaxed == total_amount:
						raise ValidationError('Duplicate exists')
		else:
			return super(AccountMove,self).create(vals_list)
	

	@api.onchange('is_exact_move_duplicate')
	def _onchange_is_exact_move_duplicate(self):
		if self.is_exact_move_duplicate:
			raise ValidationError('Duplicate Exists')