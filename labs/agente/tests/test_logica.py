"""Tests de la lógica de las herramientas. Se ejecutan en local, sin AWS:

    python3 -m unittest discover -s tests -v

La respuesta de Textract de tests/datos/ es REAL: es lo que devolvió AnalyzeExpense
para la factura del expediente 2026-0044 el 1 de diciembre de 2026, sin la geometría.
Si se probara con una respuesta inventada, el test solo demostraría que el código
entiende lo que yo creo que devuelve Textract.
"""
import json
import sys
import unittest
from decimal import Decimal
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "herramientas"))
sys.path.insert(0, str(RAIZ))

import logica  # noqa: E402


class ImporteANumero(unittest.TestCase):
    def test_formato_espanol_con_millares(self):
        self.assertEqual(logica.importe_a_numero("1.240,00 €"), Decimal("1240.00"))

    def test_sin_espacio_antes_del_euro(self):
        # Textract devolvió literalmente '52,50€' en una de las líneas.
        self.assertEqual(logica.importe_a_numero("52,50€"), Decimal("52.50"))

    def test_millares_sin_decimales_no_es_un_decimal(self):
        # El error clásico: leer 1.240 como uno coma veinticuatro.
        self.assertEqual(logica.importe_a_numero("1.240"), Decimal("1240"))

    def test_punto_decimal_se_respeta(self):
        self.assertEqual(logica.importe_a_numero("52.5"), Decimal("52.5"))

    def test_millon(self):
        self.assertEqual(logica.importe_a_numero("1.234.567,89"), Decimal("1234567.89"))

    def test_cantidad_entera(self):
        self.assertEqual(logica.importe_a_numero("4"), Decimal("4"))

    def test_texto_sin_cifras(self):
        self.assertIsNone(logica.importe_a_numero("TOTAL"))
        self.assertIsNone(logica.importe_a_numero(None))
        self.assertIsNone(logica.importe_a_numero(""))


class FechaAIso(unittest.TestCase):
    def test_dia_mes_anio(self):
        self.assertEqual(logica.fecha_a_iso("24/11/2026"), "2026-11-24")

    def test_un_solo_digito(self):
        self.assertEqual(logica.fecha_a_iso("5/3/2026"), "2026-03-05")

    def test_formato_desconocido_no_se_inventa(self):
        self.assertEqual(logica.fecha_a_iso("noviembre de 2026"), "noviembre de 2026")


class InterpretarFactura(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        respuesta = json.loads((RAIZ / "tests" / "datos" / "textract_2026-0044.json").read_text(encoding="utf-8"))
        cls.factura = logica.interpretar_factura(respuesta)
        originales = json.loads((RAIZ / "datos" / "facturas.json").read_text(encoding="utf-8"))
        cls.original = next(f for f in originales if f["expediente"] == "2026-0044")

    def test_cabecera(self):
        self.assertEqual(self.factura["taller"], self.original["taller"]["nombre"])
        self.assertEqual(self.factura["numero_factura"], self.original["numero"])
        self.assertEqual(self.factura["fecha_factura"], "2026-11-24")
        self.assertEqual(self.factura["cliente"], self.original["cliente"])
        self.assertEqual(self.factura["matricula"], self.original["matricula"])

    def test_totales_coinciden_con_la_factura_dibujada(self):
        from generar_facturas import totales
        esperado = totales(self.original)
        self.assertEqual(Decimal(str(self.factura["base_imponible"])), esperado["base"])
        self.assertEqual(Decimal(str(self.factura["iva"])), esperado["iva"])
        self.assertEqual(Decimal(str(self.factura["total"])), esperado["total"])

    def test_lineas_coinciden_una_a_una(self):
        self.assertEqual(len(self.factura["lineas"]), len(self.original["lineas"]))
        for leida, real in zip(self.factura["lineas"], self.original["lineas"]):
            self.assertEqual(leida["concepto"], real["concepto"])
            self.assertEqual(Decimal(str(leida["importe_sin_iva"])), Decimal(str(real["precio"])) * real["cantidad"])

    def test_detecta_que_las_lineas_suman_la_base(self):
        self.assertTrue(self.factura["las_lineas_suman_la_base"])

    def test_avisa_si_falta_una_linea(self):
        respuesta = json.loads((RAIZ / "tests" / "datos" / "textract_2026-0044.json").read_text(encoding="utf-8"))
        respuesta["ExpenseDocuments"][0]["LineItemGroups"][0]["LineItems"].pop()
        self.assertFalse(logica.interpretar_factura(respuesta)["las_lineas_suman_la_base"])

    def test_documento_sin_factura(self):
        self.assertIn("error", logica.interpretar_factura({"ExpenseDocuments": []}))


class ResumirFoto(unittest.TestCase):
    # Valores reales de Rekognition para la foto del Seat León (redondeados).
    ETIQUETAS = [{"Name": "Car", "Confidence": 99.9}, {"Name": "Bumper", "Confidence": 99.1},
                 {"Name": "Person", "Confidence": 74.0}, {"Name": "License Plate", "Confidence": 56.0}]
    TEXTOS = [{"Type": "LINE", "DetectedText": "LEON", "Confidence": 97.0},
              {"Type": "WORD", "DetectedText": "LEON", "Confidence": 97.0},
              {"Type": "LINE", "DetectedText": "VI", "Confidence": 40.0}]

    def test_descarta_lo_poco_fiable(self):
        r = logica.resumir_foto(self.ETIQUETAS, self.TEXTOS)
        self.assertTrue(r["es_un_vehiculo"])
        self.assertEqual(r["etiquetas"], ["Car", "Bumper"])
        self.assertEqual(r["texto_legible_en_la_foto"], ["LEON"])

    def test_foto_que_no_es_un_coche(self):
        r = logica.resumir_foto([{"Name": "Dog", "Confidence": 99.0}], [])
        self.assertFalse(r["es_un_vehiculo"])


class ValidarResolucion(unittest.TestCase):
    def valida(self, **cambios):
        datos = {
            "expediente": "2026-0042", "tramitador": "alumno5", "decision": "ACEPTAR", "importe_a_pagar": 940.00,
            "motivo": "Siniestro cubierto. Factura 1.240,00 € menos franquicia de 300 €.",
            "carta_cliente": "Estimada Sra. García: le comunicamos que hemos aceptado su siniestro y le abonaremos 940,00 euros en un plazo máximo de 30 días.",
        }
        datos.update(cambios)
        return datos

    def errores(self, datos, existe=True, total=1240.00):
        return logica.validar_resolucion(datos, existe, total)

    def test_resolucion_correcta(self):
        self.assertEqual(self.errores(self.valida()), [])

    def test_expediente_inexistente(self):
        self.assertTrue(self.errores(self.valida(), existe=False))

    def test_expediente_mal_formado(self):
        self.assertTrue(self.errores(self.valida(expediente="42")))

    def test_decision_inventada(self):
        self.assertTrue(self.errores(self.valida(decision="APROBAR")))

    def test_decision_en_minusculas(self):
        self.assertTrue(self.errores(self.valida(decision="aceptar")))

    def test_aceptar_sin_pagar(self):
        self.assertTrue(self.errores(self.valida(importe_a_pagar=0)))

    def test_denegar_pagando(self):
        self.assertTrue(self.errores(self.valida(decision="DENEGAR", importe_a_pagar=100)))

    def test_escalar_pagando(self):
        self.assertTrue(self.errores(self.valida(decision="ESCALAR", importe_a_pagar=100)))

    def test_denegar_y_escalar_con_cero_son_validas(self):
        self.assertEqual(self.errores(self.valida(decision="DENEGAR", importe_a_pagar=0)), [])
        self.assertEqual(self.errores(self.valida(decision="ESCALAR", importe_a_pagar=0)), [])

    def test_pagar_mas_que_la_factura(self):
        self.assertTrue(self.errores(self.valida(importe_a_pagar=1240.01)))

    def test_pagar_justo_la_factura_es_valido(self):
        # Caso de lunas: sin franquicia se paga la factura entera.
        self.assertEqual(self.errores(self.valida(importe_a_pagar=1240.00)), [])

    def test_aceptar_sin_factura_legible(self):
        self.assertTrue(self.errores(self.valida(), total=None))

    def test_denegar_sin_factura_legible_si_se_puede(self):
        self.assertEqual(self.errores(self.valida(decision="DENEGAR", importe_a_pagar=0), total=None), [])

    def test_importe_negativo(self):
        self.assertTrue(self.errores(self.valida(importe_a_pagar=-1)))

    def test_importe_con_tres_decimales(self):
        self.assertTrue(self.errores(self.valida(importe_a_pagar=940.005)))

    def test_importe_como_texto(self):
        self.assertTrue(self.errores(self.valida(importe_a_pagar="940,00")))

    def test_importe_booleano(self):
        self.assertTrue(self.errores(self.valida(importe_a_pagar=True)))

    def test_tramitador_con_mayusculas(self):
        self.assertTrue(self.errores(self.valida(tramitador="Alumno5")))

    def test_sin_motivo(self):
        self.assertTrue(self.errores(self.valida(motivo="ok")))

    def test_sin_carta(self):
        self.assertTrue(self.errores(self.valida(carta_cliente="Aceptado.")))

    def test_devuelve_todos_los_errores_a_la_vez(self):
        # Así el agente los corrige en una sola vuelta en vez de ir de uno en uno.
        malos = self.valida(decision="QUIZA", tramitador="X", motivo="")
        self.assertGreaterEqual(len(self.errores(malos)), 3)


if __name__ == "__main__":
    unittest.main()
