from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        # Remember which Google account was used to sign in, so the dashboard can mark it.
        from allauth.account.signals import user_logged_in

        def remember_login_account(request, user, **kwargs):
            sociallogin = kwargs.get("sociallogin")
            account = getattr(sociallogin, "account", None)
            if request is not None and account is not None and account.uid:
                request.session["chime_login_uid"] = account.uid

        user_logged_in.connect(remember_login_account, dispatch_uid="chime_remember_login_account")
