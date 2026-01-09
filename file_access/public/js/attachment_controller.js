window.FILE_ACCESS_DOCTYPES = [];

// Load allowed doctypes once
frappe.call({
    method: "file_access.api.settings.get_attachment_doctypes",
    callback(r) {
        window.FILE_ACCESS_DOCTYPES = r.message || [];

        register_attachment_handlers();
    }
});
function register_attachment_handlers() {
    if (!window.FILE_ACCESS_DOCTYPES.length) {
        return;
    }

    window.FILE_ACCESS_DOCTYPES.forEach((doctype) => {

        frappe.ui.form.on(doctype, {
            onload(frm) {
                if (!frm.attachments) return;
                // Disable default refresh
                frm.attachments.refresh = function () {};
            },

            refresh(frm) {
                applyFilteredAttachments(frm);
            }
        });
    });
}
function applyFilteredAttachments(frm) {
    frappe.call({
        method: "file_access.api.get_files.get_filtered_attachments",
        args: {
            doctype: frm.doctype,
            name: frm.docname
        },
        callback(r) {
            const files = r.message || [];

            if (!frm.attachments) return;

            // Ensure UI exists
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
}
