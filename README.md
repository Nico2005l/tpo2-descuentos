# TPO2 - Sistema de Descuentos

Pipeline de CI/CD con automatización de pruebas usando **Python + pytest + GitHub Actions**.

## Estructura del proyecto

```
tpo2_project/
├── app/
│   ├── __init__.py
│   └── discount_system.py     # Lógica de negocio
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_discount_system.py  # Tests automatizados
├── resources/
│   └── reports/               # Reportes HTML generados
├── .github/
│   └── workflows/
│       └── ci.yml             # Pipeline GitHub Actions
├── main.py                    # Punto de entrada
├── pytest.ini
├── requirements.txt
└── README.md
```

## Ejecutar localmente

```bash
pip install -r requirements.txt
pytest
```

## Ver demo

```bash
python main.py
```
