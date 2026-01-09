window.FILE_ACCESS_DOCTYPES = [
    "Employee",
    "Salary Slip",
    "Expense Claim",
    "Purchase Invoice"
];

window.FILE_ACCESS_DOCTYPES.forEach((doctype) => {
    frappe.ui.form.on(doctype, {
        refresh(frm) {
            applyFilteredAttachments(frm);
        },
        onload(frm) {
            if (!frm.attachments) return;
            // Stop default refresh
            frm.attachments.refresh = function () {};
        }
    });
});

window.applyFilteredAttachments = function (frm) {
    frappe.call({
        method: "file_access.api.get_files.get_filtered_attachments",
        args: {
            doctype: frm.doctype,
            name: frm.docname
        },
        callback(r) {
            const files = r.message || [];

            if (!frm.attachments) return;

            // Ensure attachment UI exists
            frm.attachments.make();

            // Reset internal state
            frm.attachments.attachments = [];

            // Remove existing rows
            frm.attachments.parent.find(".attachment-row").remove();

            // Render filtered attachments
            frm.attachments.render_attachments(files);

            frm.attachments.parent.show();
        }
    });
};
