import frappe
from frappe.model.document import Document


class InstallationCompletion(Document):
	def before_save(self):
		doc=frappe.get_doc("Installation Request",self.request)
		doc.status='Completed'
		doc.save()
