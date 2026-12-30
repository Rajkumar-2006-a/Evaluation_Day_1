
frappe.ui.form.on("Warranty register", {
    serial_no(frm)
    {

        if(frm.doc.serial_no.length>=15)
        {
        frm.call('find').then(
            (r)=>
            {
            console.log(r.message)
            frm.set_value('warrenty_status',r.message.status)
            frappe.show_alert({message:"Serial No verified",indicator:'green'},2)
            console.log("exe")
            }
        )
        }
    }
});
