app_name = "file_access"
app_title = "File Access"
app_publisher = "Sowaan"
app_description = "To define file access policies and rights to restrict role based files"
app_email = "amir.baloch@ahwaal.com"
app_license = "mit"


# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "file_access",
# 		"logo": "/assets/file_access/logo.png",
# 		"title": "File Access",
# 		"route": "/file_access",
# 		"has_permission": "file_access.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/file_access/css/file_access.css"
# app_include_js = "/assets/file_access/js/file_access.js"
app_include_js = [
    "/assets/file_access/js/attachment_controller.js"
]
# include js, css files in header of web template
# web_include_css = "/assets/file_access/css/file_access.css"
# web_include_js = "/assets/file_access/js/file_access.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "file_access/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {
#     "Employee": "public/js/employee.js"
# }
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "file_access/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "file_access.utils.jinja_methods",
# 	"filters": "file_access.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "file_access.install.before_install"
# after_install = "file_access.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "file_access.uninstall.before_uninstall"
# after_uninstall = "file_access.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "file_access.utils.before_app_install"
# after_app_install = "file_access.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "file_access.utils.before_app_uninstall"
# after_app_uninstall = "file_access.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "file_access.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

permission_query_conditions = {
    "File": "file_access.permissions.file_permission_query"
}
# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

override_doctype_class = {
    "File": "file_access.overrides.file.FileOverride"
}
# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events
# doc_events = {
#     "File": {
#         "after_insert": "file_access.overrides.file_hooks.on_file_attached"
#     }
# }
# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"file_access.tasks.all"
# 	],
# 	"daily": [
# 		"file_access.tasks.daily"
# 	],
# 	"hourly": [
# 		"file_access.tasks.hourly"
# 	],
# 	"weekly": [
# 		"file_access.tasks.weekly"
# 	],
# 	"monthly": [
# 		"file_access.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "file_access.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "file_access.event.get_events"
# }
override_whitelisted_methods = {
    "frappe.utils.file_manager.download_file":
        "file_access.overrides.download.download_file"
}

#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "file_access.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["file_access.utils.before_request"]
# after_request = ["file_access.utils.after_request"]

# Job Events
# ----------
# before_job = ["file_access.utils.before_job"]
# after_job = ["file_access.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"file_access.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

