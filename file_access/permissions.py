import frappe

def file_permission_query(user):
    settings = frappe.get_single("File Access Settings")
    
    # Hard deny if settings missing or disabled
    if not settings or not settings.enabled:
        return "1=0"

    roles = frappe.get_roles(user)

    # Explicit System Manager bypass
    if settings.always_allow_system_manager and "System Manager" in roles:
        return ""

    base_condition = "`tabFile`.`is_folder` = 1"

    if settings.access_mode == "All":
        return base_condition

    if settings.access_mode == "Self":
        return f"""
            ({base_condition})
            OR (`tabFile`.`owner` = '{user}')
        """

    if settings.access_mode == "Self & Roles":
        allowed_roles = [r.role for r in settings.allowed_roles or []]

        if not allowed_roles:
            return f"""
                ({base_condition})
                OR (`tabFile`.`owner` = '{user}')
            """

        role_list = ", ".join(f"'{r}'" for r in allowed_roles)

        return f"""
            ({base_condition})
            OR (`tabFile`.`owner` = '{user}')
            OR EXISTS (
                SELECT 1
                FROM `tabHas Role`
                WHERE parent = '{user}'
                AND role IN ({role_list})
            )
        """

    # Failsafe: only folders
    return base_condition
