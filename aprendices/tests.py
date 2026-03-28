from django.test import RequestFactory, TestCase

from .forms import AprendizForm
from .models import Aprendiz
from .views import main


def aprendiz_data(**overrides):
    data = {
        "documento_identidad": "1000001001",
        "nombre": "Sofia",
        "apellido": "Ramirez",
        "telefono": "3001112233",
        "fecha_nacimiento": "2004-07-15",
        "correo_electronico": "sofia.ramirez@example.com",
        "ciudad": "Bogota",
        "programa": "ADSO",
    }
    data.update(overrides)
    return data


class AprendizTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.aprendiz = Aprendiz.objects.create(**aprendiz_data())

    # 1ra prueba
    def test_str_devuelve_nombre_y_apellido(self):
        self.assertEqual(str(self.aprendiz), "Sofia Ramirez")

    # 2da prueba
    def test_form_valido_con_datos_completos(self):
        form = AprendizForm(
            data=aprendiz_data(
                documento_identidad="1000001002",
                correo_electronico="form.ok@example.com",
            )
        )
        self.assertTrue(form.is_valid())

    # 3ra prueba
    def test_form_permite_mismo_correo_en_actualizacion(self):
        form = AprendizForm(
            data=aprendiz_data(nombre="Sofia Maria"),
            instance=self.aprendiz,
        )
        self.assertTrue(form.is_valid())

    # 4ta prueba
    def test_form_rechaza_telefono_con_caracteres_no_numericos(self):
        form = AprendizForm(
            data=aprendiz_data(
                documento_identidad="1000001003",
                correo_electronico="bad.phone@example.com",
                telefono="30011A22B3",
            )
        )
        self.assertFalse(form.is_valid())
        self.assertIn("telefono", form.errors)

    # 5ta prueba
    def test_main_view_renderiza_contenido_principal(self):
        request = self.factory.get("/")
        response = main(request)
        self.assertEqual(response.status_code, 200)
        self.assertIn("Bienvenido a SENA APP", response.content.decode("utf-8"))
