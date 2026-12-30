frappe.ready(function () {
	
	frappe.web_form.on('serial_number', (field, value)=>{
    if(value.length>=15)
    {
    frappe.call({
        method:'pixtron.api.validate_serial_no',
        args:{serial:value},
        callback:(r)=>
        {
            if(!r.message.status)
            {
                frappe.throw("Invalid Serial No")
            }
            else
            {
                frappe.show_alert({ message: 'Serial No verified', indicator: 'green' }, 2);
                frappe.web_form.set_value('product',r.message.item)
            }
        }
    })
    }
});
});
