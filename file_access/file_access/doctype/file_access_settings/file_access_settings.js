// Copyright (c) 2026, Sowaan and contributors
// For license information, please see license.txt

frappe.ui.form.on("File Access Settings", {
    refresh(frm) {
        toggle_allowed_roles_warning(frm);
    },

    access_mode(frm) {
        toggle_allowed_roles_warning(frm);
    },

    allowed_roles(frm) {
        toggle_allowed_roles_warning(frm);
    }
});

function toggle_allowed_roles_warning(frm) {
    const is_self_mode = frm.doc.access_mode === "Self";
    const has_roles = (frm.doc.allowed_roles || []).length > 0;

    if (is_self_mode && has_roles) {
        frappe.show_alert(
            {// frappe.ui.form.on("File Access Settings", {
// 	refresh(frm) {

// 	},
// });

                message: __(
                    "Allowed Roles are ignored when Access Mode is set to <b>Self</b>."
                ),
                indicator: "orange"
            },
            7
        );
    }
}
