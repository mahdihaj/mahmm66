from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    phone = models.CharField("رقم الهاتف", max_length=20, blank=True)
    is_customer = models.BooleanField("عميل", default=True)
    is_vendor = models.BooleanField("بائع", default=False)

    class Meta:
        verbose_name = "مستخدم"
        verbose_name_plural = "المستخدمون"

    def __str__(self):
        return self.username


class Address(models.Model):
    user = models.ForeignKey(User, verbose_name="المستخدم",
                             on_delete=models.CASCADE, related_name="addresses")
    city = models.CharField("المدينة", max_length=120)
    street = models.CharField("الشارع", max_length=255)
    postal_code = models.CharField("الرمز البريدي", max_length=20, blank=True)
    is_default = models.BooleanField("العنوان الافتراضي", default=False)

    class Meta:
        verbose_name = "عنوان"
        verbose_name_plural = "العناوين"

    def __str__(self):
        return f"{self.city} - {self.street}"


class Profile(models.Model):
    user = models.OneToOneField(User, verbose_name="المستخدم",
                                on_delete=models.CASCADE, related_name="profile")
    avatar = models.ImageField("الصورة الشخصية", upload_to="avatars/", blank=True, null=True)
    bio = models.TextField("نبذة", blank=True)

    class Meta:
        verbose_name = "ملف شخصي"
        verbose_name_plural = "الملفات الشخصية"

    def __str__(self):
        return self.user.username
