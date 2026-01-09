import frappe

@frappe.whitelist()
def get_filtered_attachments(doctype, name):
    user = frappe.session.user
    roles = set(frappe.get_roles(user))
    settings = frappe.get_single("File Access Settings")

    files = frappe.get_all(
        "File",
        fields=["name", "file_name", "file_url", "is_private", "owner"],
        filters={
            "attached_to_doctype": doctype,
            "attached_to_name": name,
        },
    )

    # 🔹 If settings missing or disabled → do not restrict
    if not settings or not settings.enabled:
        return files

    # 🔹 Explicit System Manager bypass
    if (
        settings.always_allow_system_manager
        and "System Manager" in roles
    ):
        return files

    # 🔹 Access Mode: Self
    if settings.access_mode == "Self":
        return [f for f in files if f.owner == user]

    # 🔹 Access Mode: Self & Roles
    if settings.access_mode == "Self & Roles":
        allowed_roles = {r.role for r in settings.allowed_roles or []}

        if roles & allowed_roles:
            return files

        return [f for f in files if f.owner == user]

    # 🔹 Fallback: return all
    return files
