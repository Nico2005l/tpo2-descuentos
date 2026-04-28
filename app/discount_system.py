"""
Sistema de Descuentos
Módulo principal con la lógica de negocio para calcular descuentos.
"""


class DiscountSystem:
    """
    Sistema de cálculo de descuentos para una tienda.

    Reglas de negocio:
    - Cliente regular: sin descuento base
    - Cliente VIP: 10% de descuento base
    - Cliente premium: 20% de descuento base
    - Cupón de descuento adicional (porcentaje sobre precio ya descontado)
    - Compras >= $1000 reciben 5% adicional por volumen
    """

    VALID_CUSTOMER_TYPES = ("regular", "vip", "premium")
    CUSTOMER_DISCOUNTS = {
        "regular": 0.0,
        "vip": 0.10,
        "premium": 0.20,
    }
    VOLUME_THRESHOLD = 1000.0
    VOLUME_DISCOUNT = 0.05

    def __init__(self):
        self.valid_coupons = {
            "SAVE10": 0.10,
            "SAVE20": 0.20,
            "PROMO5": 0.05,
        }

    def validate_inputs(self, price: float, customer_type: str, quantity: int) -> None:
        """Valida los parámetros de entrada."""
        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("El precio debe ser un número mayor o igual a 0.")
        if customer_type not in self.VALID_CUSTOMER_TYPES:
            raise ValueError(
                f"Tipo de cliente inválido. Use: {self.VALID_CUSTOMER_TYPES}"
            )
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("La cantidad debe ser un entero positivo.")

    def apply_coupon(self, price: float, coupon_code: str) -> float:
        """Aplica un cupón de descuento al precio."""
        if coupon_code is None:
            return price
        coupon_code = coupon_code.strip().upper()
        if coupon_code not in self.valid_coupons:
            raise ValueError(f"Cupón '{coupon_code}' inválido o expirado.")
        discount = self.valid_coupons[coupon_code]
        return round(price * (1 - discount), 2)

    def calculate_final_price(
        self,
        price: float,
        customer_type: str,
        quantity: int = 1,
        coupon_code: str = None,
    ) -> dict:
        """
        Calcula el precio final aplicando todos los descuentos.

        Args:
            price: Precio unitario del producto.
            customer_type: Tipo de cliente ('regular', 'vip', 'premium').
            quantity: Cantidad de unidades.
            coupon_code: Código de cupón opcional.

        Returns:
            dict con desglose del precio final.
        """
        self.validate_inputs(price, customer_type, quantity)

        subtotal = round(price * quantity, 2)

        # Descuento por tipo de cliente
        customer_discount_rate = self.CUSTOMER_DISCOUNTS[customer_type]
        price_after_customer = round(subtotal * (1 - customer_discount_rate), 2)

        # Descuento por volumen
        volume_discount_applied = False
        price_after_volume = price_after_customer
        if price_after_customer >= self.VOLUME_THRESHOLD:
            price_after_volume = round(
                price_after_customer * (1 - self.VOLUME_DISCOUNT), 2
            )
            volume_discount_applied = True

        # Descuento por cupón
        final_price = self.apply_coupon(price_after_volume, coupon_code)

        total_saved = round(subtotal - final_price, 2)

        return {
            "subtotal": subtotal,
            "customer_type": customer_type,
            "customer_discount_rate": customer_discount_rate,
            "volume_discount_applied": volume_discount_applied,
            "coupon_code": coupon_code,
            "total_saved": total_saved,
            "final_price": final_price,
        }
