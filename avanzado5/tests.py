from django.test import TestCase


class ListaTests(TestCase):
    def test_lista_esta_disponible_en_la_ruta_de_la_app(self):
        response = self.client.get("/avanzado5/")

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "avanzado5/lista.html")
