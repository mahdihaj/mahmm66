from django.db import models


class Category(models.Model):
    name = models.CharField("اسم التصنيف", max_length=255)
    slug = models.SlugField("الرابط", unique=True)

    class Meta:
        verbose_name = "تصنيف"
        verbose_name_plural = "التصنيفات"

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(Category, verbose_name="التصنيف",
                                 on_delete=models.CASCADE, related_name="products")
    name = models.CharField("اسم المنتج", max_length=255)
    slug = models.SlugField("الرابط", unique=True)
    description = models.TextField("الوصف", blank=True)
    price = models.DecimalField("السعر", max_digits=10, decimal_places=2)
    is_active = models.BooleanField("مفعل", default=True)
    created_at = models.DateTimeField("تاريخ الإنشاء", auto_now_add=True)

    class Meta:
        verbose_name = "منتج"
        verbose_name_plural = "المنتجات"

    def __str__(self):
        return self.name


class ProductImage(models.Model):
    product = models.ForeignKey(Product, verbose_name="المنتج",
                                on_delete=models.CASCADE, related_name="images")
    image = models.ImageField("الصورة", upload_to="products/")

    class Meta:
        verbose_name = "صورة المنتج"
        verbose_name_plural = "صور المنتجات"


class Inventory(models.Model):
    product = models.OneToOneField(Product, verbose_name="المنتج",
                                   on_delete=models.CASCADE, related_name="inventory")
    quantity = models.PositiveIntegerField("الكمية", default=0)

    class Meta:
        verbose_name = "المخزون"
        verbose_name_plural = "المخزون"

    def __str__(self):
        return f"{self.product.name} - {self.quantity}"
