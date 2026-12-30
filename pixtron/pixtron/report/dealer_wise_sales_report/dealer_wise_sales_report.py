
import frappe
from frappe import _


def execute(filters: dict | None = None):
	"""Return columns and data for the report.

	This is the main entry point for the report. It accepts the filters as a
	dictionary and should return columns and data. It is called by the framework
	every time the report is refreshed or a filter is updated.
	"""
	columns = get_columns()
	data = get_data()

	return columns, data

def execute_snapshot_report(filters: dict | None = None):
	"""Return columns and data for the report.

	This is the main entry point for snapshot report. When 'Synced
	Report' is enabled in report, framework will call this method
	every time the report is refreshed or a filter is updated. It
	accepts the same filters as normal execute. But a utility method -
	get_latest_sync, is also imported.

	"""
	from frappe.database.duckdb.database import get_latest_sync

	columns = get_columns()
	data = get_data()

	return columns, data

def get_columns() -> list[dict]:
	"""Return columns for the report.

	One field definition per column, just like a DocType field definition.
	"""
	return [
		{
            "label": "Dealer",
            "fieldname": "customer",
            "fieldtype": "Link",
            "options": "Customer",
        },
		{
            "label":"Purchased Item",
            "fieldname": "item",
            "fieldtype": "Link",
			"options":'Item'
        },
        {
            "label":"From date",
            "fieldname": "from_date",
            "fieldtype": "Date",
        },
		{
            "label":"To Date",
            "fieldname": "to_date",
            "fieldtype": "Date",
        },
        {
            "label":"Purchased Qty",
            "fieldname": "purchased_qty",
            "fieldtype": "Int",
        },
        {
            "label":"Sold Qty",
            "fieldname": "sold_qty",
            "fieldtype": "Int",
        },
	]


def get_data() -> list[list]:
	parent=frappe.qb.DocType("Dealer Sales Report")
	child=frappe.qb.DocType("Dealer Sales Item")

	query=frappe.qb.from_(parent).join(child).on(child.parent == parent.name).select(parent.customer,parent.from_date,parent.to_date,child.item,child.purchased_qty,child.sold_qty).orderby(child.sold_qty, order=frappe.qb.desc)
	res=query.run(as_dict=True)
	return res