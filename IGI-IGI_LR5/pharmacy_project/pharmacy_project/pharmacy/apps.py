from django.apps import AppConfig


class PharmacyConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'pharmacy'

    def ready(self):
        # Автосоздание суперпользователя и демо-пользователя (если не существуют)
        try:
            from django.contrib.auth import get_user_model
            from django.db.utils import OperationalError, ProgrammingError
            User = get_user_model()
            try:
                admin_user = User.objects.filter(username='admin').first()
                if not admin_user:
                    admin_user = User.objects.create_superuser(
                        username='admin',
                        email='admin@example.com',
                        password='Admin1234!',
                        user_type='E',
                        phone='+375 (29) 123-45-67'
                    )
                else:
                    # Гарантируем флаги админа
                    updated = False
                    if not admin_user.is_staff:
                        admin_user.is_staff = True; updated = True
                    if not admin_user.is_superuser:
                        admin_user.is_superuser = True; updated = True
                    if not getattr(admin_user, 'user_type', None):
                        admin_user.user_type = 'E'; updated = True
                    if not getattr(admin_user, 'phone', None):
                        admin_user.phone = '+375 (29) 123-45-67'; updated = True
                    if updated:
                        admin_user.save()
                demo_user = User.objects.filter(username='demo').first()
                if not demo_user:
                    User.objects.create_user(
                        username='demo',
                        email='demo@example.com',
                        password='User1234!',
                        user_type='C',
                        phone='+375 (29) 765-43-21'
                    )
            except (OperationalError, ProgrammingError):
                # Таблицы ещё не созданы — пропускаем
                pass
        except Exception:
            # Безопасно подавляем любые ошибки при импорте на этапе запуска
            pass