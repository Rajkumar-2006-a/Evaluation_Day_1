frappe.ready(function () {
	frappe.web_form.on('serial_no', (field, value) => {
    
    if (value.length >= 15) {
        frappe.call({
            method: "pixtron.api.find",
            args: {serial_no: value}
        }).then((r) => {
            console.log(r.message);
            frappe.web_form.set_value('warrenty_status', r.message.status);
            frappe.show_alert({ message: "Serial No verified",
                indicator: 'green'}, 2);
        });
    }
});
});
