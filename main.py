"""
Punto de entrada principal del Sistema de Descuentos.
Demuestra el uso de la clase DiscountSystem.
"""

from app.discount_system import DiscountSystem


def main():
    system = DiscountSystem()

    print("=" * 50)
    print("   SISTEMA DE DESCUENTOS - DEMO")
    print("=" * 50)

    # Caso 1: Cliente regular sin cupón
    result = system.calculate_final_price(
        price=500.0, customer_type="regular", quantity=1
    )
    print("\nCaso 1 - Cliente Regular, 1 unidad a $500:")
    print(f"  Subtotal:       ${result['subtotal']:.2f}")
    print(f"  Descuento:      {result['customer_discount_rate']*100:.0f}%")
    print(f"  Precio final:   ${result['final_price']:.2f}")

    # Caso 2: Cliente VIP con volumen
    result = system.calculate_final_price(
        price=300.0, customer_type="vip", quantity=5
    )
    print("\nCaso 2 - Cliente VIP, 5 unidades a $300:")
    print(f"  Subtotal:       ${result['subtotal']:.2f}")
    print(f"  Desc. cliente:  {result['customer_discount_rate']*100:.0f}%")
    print(f"  Desc. volumen:  {'Sí' if result['volume_discount_applied'] else 'No'}")
    print(f"  Precio final:   ${result['final_price']:.2f}")
    print(f"  Ahorro total:   ${result['total_saved']:.2f}")

    # Caso 3: Cliente Premium con cupón
    result = system.calculate_final_price(
        price=200.0, customer_type="premium", quantity=3, coupon_code="SAVE10"
    )
    print("\nCaso 3 - Cliente Premium, 3 unidades a $200, cupón SAVE10:")
    print(f"  Subtotal:       ${result['subtotal']:.2f}")
    print(f"  Desc. cliente:  {result['customer_discount_rate']*100:.0f}%")
    print(f"  Cupón:          {result['coupon_code']}")
    print(f"  Precio final:   ${result['final_price']:.2f}")
    print(f"  Ahorro total:   ${result['total_saved']:.2f}")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
