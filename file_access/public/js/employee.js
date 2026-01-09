frappe.ui.form.on("Employee", {
    refresh(frm) {
        frappe.call({
            method: "file_access.api.get_files.get_filtered_attachments",
            args: {
                doctype: frm.doctype,
                name: frm.docname
            },
            callback(r) {
                const files = r.message || [];
                console.log("Filtered attachments:", files);

                if (!frm.attachments) return;

                // 1️⃣ Ensure attachment UI exists
                frm.attachments.make();

                // 2️⃣ 🔥 RESET INTERNAL STATE (THIS IS CRITICAL)
                frm.attachments.attachments = [];

                // 3️⃣ Clear UI safely
                frm.attachments.parent.find(".attachment-row").remove();

                // 4️⃣ Render filtered attachments
                frm.attachments.render_attachments(files);

                // 5️⃣ Show attachments
                frm.attachments.parent.show();
            }
        });
    },

    onload(frm) {
        if (!frm.attachments) return;

        // Block default refresh
        frm.attachments.refresh = function () {
            return;
        };
    }
});
