
import frappe
from frappe.model.document import Document
from frappe.utils import add_days


class Warrantyregister(Document):

    def validate(self):
        doc = frappe.db.exists("Serial No", self.serial_no)
        if not doc:
            frappe.throw("Invalid Serial No. Please enter a valid Serial No")

    def before_save(self):
        doc = frappe.get_doc("Serial No", self.serial_no)
        doc.custom_customer_email = self.customer_email_address
        doc.warranty_expiry_date = add_days(
            self.purchase_date, doc.warranty_period
        )
        doc.save()
	
    def after_insert(self):
        user = frappe.db.exists("Customer", {"customer_name": self.enter_your_name})
        if not user:
            doc=frappe.new_doc("Customer")
            doc.email=self.customer_email_address
            doc.customer_name=self.enter_your_name
            doc.custom_purchased_product_sn=self.serial_no
            doc.insert()
            frappe.sendmail(
                recipients=[self.customer_email_address],
                subject="Welcome to Pixtron",
                message=f"""
                <h3>Thanks for buying our product!</h3>
                <p>If you need installation, please fill out the form
                below. Our team will contact you shortly.</p>
                <a href="http://127.0.0.1:8009/installation-request/list">Request Installation</a>
                <br><br>
                Regards,<br>
                Team Pixtron"""
            )
    @frappe.whitelist()
    def find(self):
        status = frappe.db.get_value("Serial No",self.serial_no, "status")
        return {"status": status}
