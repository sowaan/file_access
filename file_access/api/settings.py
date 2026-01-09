import frappe

@frappe.whitelist()
def get_attachment_doctypes():
    settings = frappe.get_single("File Access Settings")

    if not settings or not settings.enabled:
        return []

    doctypes = [
        d.doctype_name
        for d in (settings.allowed_doctypes or [])
        if d.doctype_name
    ]

    return doctypes
