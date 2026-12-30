import frappe
from frappe.model.document import Document
from frappe.query_builder.functions import Sum


class DealerSalesReport(Document):

    @frappe.whitelist()
    def item_update(self):
        self.highest_sold_item = ""
        highest_qty = 0
        if not self.customer:
            frappe.throw("Please select a Dealer")
        if not self.from_date or not self.to_date:
            frappe.throw("Please select From Date and To Date")
        if self.from_date > self.to_date:
            frappe.throw("From Date cannot be greater than To Date")

        SO = frappe.qb.DocType("Sales Order")
        SOI = frappe.qb.DocType("Sales Order Item")

        rows = (frappe.qb.from_(SO).join(SOI).on(SO.name == SOI.parent).select(SOI.item_code, Sum(SOI.qty).as_("qty"))
            .where(SO.customer == self.customer)
            .where(SO.status == "Completed")
            .where(SO.docstatus == 1)
            .where(SO.delivery_date.between(self.from_date, self.to_date))
            .groupby(SOI.item_code)).run(as_dict=True)

        self.set("items", [])
        for row in rows:
            self.append("items", {
                "item": row.item_code,
                "purchased_qty": row.qty,
            })

            if row.qty > highest_qty:
                highest_qty = row.qty
                self.highest_sold_item = row.item_code
