
frappe.ui.form.on("Dealer Sales Report", {
    customer(frm)
    {
    
    console.log("executed")
    frm.call("item_update").then(r=>
    {
    frm.refresh_field("items");
    }
    )

    }
});
