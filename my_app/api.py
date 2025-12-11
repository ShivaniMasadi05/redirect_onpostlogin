
import frappe
from frappe.auth import LoginManager

@frappe.whitelist(allow_guest=True)
def custom_login():
    login_manager = LoginManager()
    login_manager.authenticate()
    login_manager.post_login()

    frappe.local.response["home_page"] = "/app/my-dashboard"
