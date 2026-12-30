import frappe
def execute():
    doc=frappe.get_all("Serial No",fields=['name','warranty_period'])
    for i in doc:
        serial=frappe.get_doc('Serial No',i.name)
        serial.warranty_period=365
        serial.save()

