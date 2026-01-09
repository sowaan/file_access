import frappe
from frappe.core.doctype.file.file import File

class FileOverride(File):

    # def before_insert(self):
    #     """
    #     Enforce private files for attachments if enabled in settings
    #     """
    #     settings = frappe.get_single("File Access Settings")

    #     # 🔹 Fail open if settings missing or feature disabled
    #     if (
    #         not settings
    #         or not settings.enabled
    #         or not getattr(settings, "enforce_private_files", False)
    #     ):
    #         return

    #     user = frappe.session.user

    #     # 🔹 Explicit System Manager bypass
    #     if (
    #         settings.always_allow_system_manager
    #         and "System Manager" in frappe.get_roles(user)
    #     ):
    #         return

    #     # 🔹 Enforce only for attached files
    #     if self.attached_to_doctype and self.attached_to_name:
    #         self.is_private = 1


    def has_permission(self, permtype=None, user=None):
        user = user or frappe.session.user

        # frappe.log_error(
        #     title="FILE PERMISSION CHECK",
        #     message=f"""
        #         User: {user}
        #         Permtype: {permtype}
        #         File: {getattr(self, 'name', None)}
        #         Owner: {getattr(self, 'owner', None)}
        #         Attached To: {self.attached_to_doctype} / {self.attached_to_name}
        #         Is Folder: {self.is_folder}
        #         """
        # )

        # ---------------------------------
        # 🟢 DO NOT OVERRIDE NON-READ PERMS
        # ---------------------------------
        if permtype != "read":
            return super().has_permission(user=user, permtype=permtype)

        # ---------------------------------
        # 🔒 CUSTOM READ CONTROL
        # ---------------------------------

        settings = frappe.get_single("File Access Settings")
        if not settings or not settings.enabled:
            return False

        # Always allow folders (UI safety)
        if self.is_folder:
            return True

        # Owner can read
        if self.owner == user:
            return True

        # Role-based read access
        if settings.access_mode == "Self & Roles":
            allowed_roles = [r.role for r in settings.allowed_roles or []]
            if set(frappe.get_roles(user)) & set(allowed_roles):
                return True

        return False
