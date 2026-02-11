from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from django.db.models import QuerySet
from .models import Product
import logging

logger = logging.getLogger(__name__)


def home(request: HttpRequest) -> HttpResponse:
    """
    الصفحة الرئيسية
    """

    try:
        products: QuerySet[Product] = (
            Product.objects
            .filter(is_active=True)
            .select_related("category")
            .prefetch_related("images")
            .order_by("-created_at")
        )

        context = {
            "products": products
        }

        return render(request, "home.html", context)

    except Exception:
        logger.exception("Error loading home page")
        return render(
            request,
            "error.html",
            {"error_message": "حدث خطأ أثناء تحميل الصفحة"}
        )


def catalog_page(request: HttpRequest) -> HttpResponse:
    """
    صفحة الكتالوج الكاملة
    """

    try:
        products: QuerySet[Product] = (
            Product.objects
            .filter(is_active=True)
            .select_related("category")
            .prefetch_related("images")
            .order_by("-created_at")
        )

        context = {
            "products": products
        }

        return render(request, "catalog-t/catalog_page.html", context)

    except Exception:
        logger.exception("Error loading catalog page")
        return render(
            request,
            "error.html",
            {"error_message": "حدث خطأ أثناء تحميل الصفحة"}
        )
