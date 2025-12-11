
from . import __version__ as app_version

app_name = "my_app"
app_title = "My App"
app_publisher = "You"
app_description = "App with login redirect"
app_email = "you@example.com"
app_license = "MIT"

override_whitelisted_methods = {
    "login": "my_app.api.custom_login"
}
