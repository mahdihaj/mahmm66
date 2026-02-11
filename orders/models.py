from django.db import models
from django.conf import settings
from catalog.models import Product


class Cart(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="carts",
        verbose_name="المستخدم"
    )
    created_at = models.DateTimeField("تاريخ الإنشاء", auto_now_add=True)

    class Meta:
        verbose_name = "سلة"
        verbose_name_plural = "السلات"
        ordering = ["-created_at"]

    def __str__(self):
        return f"سلة #{self.id} - {self.user}"


class CartItem(models.Model):
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="السلة"
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name="المنتج"
    )
    quantity = models.PositiveIntegerField("الكمية", default=1)

    class Meta:
        verbose_name = "عنصر سلة"
        verbose_name_plural = "عناصر السلة"
        unique_together = ("cart", "product")

    def __str__(self):
        return f"{self.product.name} × {self.quantity}"


class Order(models.Model):

    class StatusChoices(models.TextChoices):
        PENDING = "pending", "قيد الانتظار"
        PROCESSING = "processing", "قيد المعالجة"
        SHIPPED = "shipped", "تم الشحن"
        COMPLETED = "completed", "مكتمل"
        CANCELED = "canceled", "ملغي"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="orders",
        verbose_name="المستخدم"
    )
    created_at = models.DateTimeField("تاريخ الإنشاء", auto_now_add=True)
    status = models.CharField(
        "الحالة",
        max_length=20,
        choices=StatusChoices.choices,
        default=StatusChoices.PENDING,
        db_index=True
    )
    total_price = models.DecimalField(
        "إجمالي السعر",
        max_digits=10,
        decimal_places=2,
        default=0
    )

    class Meta:
        verbose_name = "طلب"
        verbose_name_plural = "الطلبات"
        ordering = ["-created_at"]

    def __str__(self):
        return f"طلب #{self.id} - {self.user}"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="الطلب"
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name="المنتج"
    )
    quantity = models.PositiveIntegerField("الكمية")
    price = models.DecimalField("السعر", max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = "عنصر طلب"
        verbose_name_plural = "عناصر الطلب"

    def __str__(self):
        return f"{self.product.name} × {self.quantity}"


class Payment(models.Model):
    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE,
        related_name="payment",
        verbose_name="الطلب"
    )
    method = models.CharField("طريقة الدفع", max_length=50)
    paid = models.BooleanField("تم الدفع", default=False)
    paid_at = models.DateTimeField("تاريخ الدفع", blank=True, null=True)

    class Meta:
        verbose_name = "دفع"
        verbose_name_plural = "المدفوعات"

    def __str__(self):
        return f"دفع الطلب #{self.order.id}"


class Shipment(models.Model):
    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE,
        related_name="shipment",
        verbose_name="الطلب"
    )
    tracking_number = models.CharField("رقم التتبع", max_length=255, blank=True)
    shipped_at = models.DateTimeField("تاريخ الشحن", blank=True, null=True)

    class Meta:
        verbose_name = "شحنة"
        verbose_name_plural = "الشحنات"

    def __str__(self):
        return f"شحنة الطلب #{self.order.id}"
