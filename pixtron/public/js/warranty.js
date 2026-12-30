
frappe.ui.form.on('Warranty Claim', {
    refresh(frm) {
        frm.set_query("customer", function() {
        return {
            filters: {
                custom_is_dealer: 0
            }
        };
    });
    },
    serial_no(frm) {
        if (frm.doc.serial_no.length>=15) {
            frappe.db.get_doc('Serial No', frm.doc.serial_no).then(r => {
                let date = r.warranty_expiry_date;
                if (date && frappe.datetime.get_today()<=date) {
                    frm.set_value('warranty_amc_status', 'Under Warranty');
                    frappe.msgprint("Product is Under Warranty");
                }
                else 
                {
                    frm.set_value('warranty_amc_status', 'Expired');
                    frappe.msgprint("Product Warranty Expired");
                }

            });
        }
    },
    customer(frm)
    {
        console.log(frm.doc.customer)
        frappe.db.get_doc('Customer',frm.doc.customer).then(r=>
            {
            console.log(r)
            frm.set_value('serial_no',r.custom_purchased_product_sn)
            }
        )
    }
});