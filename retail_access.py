from functools import wraps
from flask import session, redirect, url_for, abort
from retail_alerts import record_alert

def retail_role_required(*allowed_roles):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):

            if not session.get("userid"):
                return redirect(url_for("login"))

            if session.get("userrole") not in allowed_roles:
                record_alert(
                    session["username"],
                    "Unauthorized Access",
                    "Attempt to access a restricted page."
                )
                abort(403)

            return func(*args, **kwargs)

        return wrapper
    return decorator