
frappe.ui.form.on("Installation Request", {
	refresh(frm) {
    
     if(frm.doc.status==='Pending')
     {
        let d=new frappe.ui.Dialog({
            title:"Installation request",
            fields:[
                {
                    fieldtype:'Link',
                    fieldname:'technician_name',
                    label:'Enter the technician name:',
                    options:'Installation Team'
                },
                  {
                    fieldtype:'Data',
                    fieldname:'mobile',
                    label:'Mobile Number'
                },
                 {
                    fieldtype:'Date',
                    fieldname:'installation_date',
                    label:'Select the date'
                },
             ],

             primary_action_label:'Proceed',
             primary_action(values){
                frm.set_value('status','Approved')
                frm.set_value('assigned_technican',values.technician_name)
                frm.set_value('installation_date',values.installation_date)
                frm.set_value('technician_mobile',values.mobile)
                frm.save()
                d.hide();
             }
        })
        d.show()
     }
	},
});


