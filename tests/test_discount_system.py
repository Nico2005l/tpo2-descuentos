"""
Tests automatizados para el Sistema de Descuentos.
Cubre casos exitosos, casos de error y casos borde (edge cases).
"""

import pytest
from app.discount_system import DiscountSystem


@pytest.fixture
def system():
    """Fixture que provee una instancia fresca del sistema para cada test."""
    return DiscountSystem()


# ─────────────────────────────────────────────
# BLOQUE 1: Casos exitosos
# ─────────────────────────────────────────────


class TestSuccessCases:
    """Tests de flujo normal / camino feliz."""

    def test_regular_customer_no_discount(self, system):
        """
        Caso exitoso 1: Un cliente regular no recibe descuento por tipo de cliente.
        Precio: $500, cantidad: 1 → precio final = $500.
        """
        result = system.calculate_final_price(
            price=500.0, customer_type="regular", quantity=1
        )
        assert result["final_price"] == 500.0
        assert result["customer_discount_rate"] == 0.0
        assert result["total_saved"] == 0.0

    def test_vip_customer_discount_applied(self, system):
        """
        Caso exitoso 2: Un cliente VIP recibe 10% de descuento.
        Precio: $200, cantidad: 1 → precio final = $180.
        """
        result = system.calculate_final_price(
            price=200.0, customer_type="vip", quantity=1
        )
        assert result["final_price"] == 180.0
        assert result["customer_discount_rate"] == 0.10

    def test_premium_customer_discount_applied(self, system):
        """
        Caso exitoso 3: Un cliente premium recibe 20% de descuento.
        Precio: $250, cantidad: 1 → precio final = $200.
        """
        result = system.calculate_final_price(
            price=250.0, customer_type="premium", quantity=1
        )
        assert result["final_price"] == 200.0

    def test_valid_coupon_save10(self, system):
        """
        Caso exitoso 4: Cupón SAVE10 aplica 10% adicional.
        Cliente regular, $100, cupón SAVE10 → $90.
        """
        result = system.calculate_final_price(
            price=100.0, customer_type="regular", quantity=1, coupon_code="SAVE10"
        )
        assert result["final_price"] == 90.0

    def test_volume_discount_applied(self, system):
        """
        Caso exitoso 5: Compras >= $1000 reciben 5% adicional de descuento por volumen.
        Cliente regular, $500, cantidad: 3 → subtotal $1500 → descuento volumen 5%.
        """
        result = system.calculate_final_price(
            price=500.0, customer_type="regular", quantity=3
        )
        # subtotal = 1500, volumen 5% → 1500 * 0.95 = 1425
        assert result["volume_discount_applied"] is True
        assert result["final_price"] == 1425.0

    def test_combined_discounts_vip_volume_coupon(self, system):
        """
        Caso exitoso 6: Combinación de descuentos VIP + volumen + cupón.
        $300 x 5 = $1500 subtotal.
        VIP 10% → $1350.
        Volumen 5% → $1282.50.
        Cupón SAVE10 10% → $1154.25.
        """
        result = system.calculate_final_price(
            price=300.0, customer_type="vip", quantity=5, coupon_code="SAVE10"
        )
        assert result["subtotal"] == 1500.0
        assert result["volume_discount_applied"] is True
        assert result["final_price"] == 1154.25


# ─────────────────────────────────────────────
# BLOQUE 2: Casos de error
# ─────────────────────────────────────────────


class TestErrorCases:
    """Tests que verifican el manejo correcto de entradas inválidas."""

    def test_negative_price_raises_error(self, system):
        """
        Caso error 1: Precio negativo debe lanzar ValueError.
        """
        with pytest.raises(ValueError, match="precio"):
            system.calculate_final_price(
                price=-10.0, customer_type="regular", quantity=1
            )

    def test_invalid_customer_type_raises_error(self, system):
        """
        Caso error 2: Tipo de cliente desconocido debe lanzar ValueError.
        """
        with pytest.raises(ValueError, match="Tipo de cliente"):
            system.calculate_final_price(
                price=100.0, customer_type="gold", quantity=1
            )

    def test_zero_quantity_raises_error(self, system):
        """
        Caso error 3: Cantidad de 0 unidades debe lanzar ValueError.
        """
        with pytest.raises(ValueError, match="cantidad"):
            system.calculate_final_price(
                price=100.0, customer_type="regular", quantity=0
            )

    def test_negative_quantity_raises_error(self, system):
        """
        Caso error 4: Cantidad negativa debe lanzar ValueError.
        """
        with pytest.raises(ValueError, match="cantidad"):
            system.calculate_final_price(
                price=100.0, customer_type="regular", quantity=-5
            )

    def test_invalid_coupon_raises_error(self, system):
        """
        Caso error 5: Cupón inválido debe lanzar ValueError.
        """
        with pytest.raises(ValueError, match="Cupón"):
            system.calculate_final_price(
                price=100.0, customer_type="regular", quantity=1, coupon_code="FAKE99"
            )


# ─────────────────────────────────────────────
# BLOQUE 3: Casos borde (edge cases)
# ─────────────────────────────────────────────


class TestEdgeCases:
    """Tests con valores límite y situaciones extremas."""

    def test_price_zero(self, system):
        """
        Edge case 1: Precio = $0 debe resultar en precio final = $0.
        """
        result = system.calculate_final_price(
            price=0.0, customer_type="regular", quantity=1
        )
        assert result["final_price"] == 0.0
        assert result["total_saved"] == 0.0

    def test_exactly_at_volume_threshold(self, system):
        """
        Edge case 2: Total exactamente en el umbral de $1000 activa el descuento de volumen.
        Cliente regular, $1000, cantidad: 1 → descuento volumen = sí.
        Precio final = 1000 * 0.95 = $950.
        """
        result = system.calculate_final_price(
            price=1000.0, customer_type="regular", quantity=1
        )
        assert result["volume_discount_applied"] is True
        assert result["final_price"] == 950.0

    def test_just_below_volume_threshold(self, system):
        """
        Edge case 3: Total de $999.99 NO activa el descuento de volumen.
        """
        result = system.calculate_final_price(
            price=999.99, customer_type="regular", quantity=1
        )
        assert result["volume_discount_applied"] is False
        assert result["final_price"] == 999.99

    def test_large_quantity(self, system):
        """
        Edge case 4: Cantidad muy grande (1000 unidades) se procesa correctamente.
        """
        result = system.calculate_final_price(
            price=1.0, customer_type="regular", quantity=1000
        )
        # subtotal = 1000 → volumen aplica → 1000 * 0.95 = 950
        assert result["subtotal"] == 1000.0
        assert result["volume_discount_applied"] is True
        assert result["final_price"] == 950.0

    def test_coupon_case_insensitive(self, system):
        """
        Edge case 5: Los cupones deben aceptarse en minúsculas también.
        """
        result = system.calculate_final_price(
            price=100.0, customer_type="regular", quantity=1, coupon_code="save10"
        )
        assert result["final_price"] == 90.0

    def test_non_integer_quantity_raises_error(self, system):
        """
        Edge case 6: Cantidad de tipo float debe lanzar ValueError.
        """
        with pytest.raises(ValueError, match="cantidad"):
            system.calculate_final_price(
                price=100.0, customer_type="regular", quantity=1.5
            )

    def test_premium_plus_volume_no_coupon(self, system):
        """
        Edge case 7: Descuento máximo sin cupón (premium + volumen).
        $500 x 3 = $1500 → premium 20% → $1200 → volumen 5% → $1140.
        """
        result = system.calculate_final_price(
            price=500.0, customer_type="premium", quantity=3
        )
        assert result["subtotal"] == 1500.0
        assert result["volume_discount_applied"] is True
        assert result["final_price"] == 1140.0
