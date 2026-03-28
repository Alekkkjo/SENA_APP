from django.http import Http404
from django.test import RequestFactory, TestCase

from .forms import InstructorForm
from .models import Instructor
from .views import detalle_instructor, instructores, main


def instructor_data(**overrides):
    data = {
        "tipo_documento": "CC",
        "numero_documento": "90020001",
        "nombre": "Diana",
        "apellido": "Suarez",
        "fecha_nacimiento": "1988-02-12",
        "telefono": "3002223344",
        "correo": "diana.suarez@example.com",
        "ciudad": "Bogota",
        "direccion": "Calle 10 # 20-30",
        "nivel_educativo": "ESP",
        "especialidad": "Desarrollo Web",
        "anos_experiencia": 7,
        "activo": True,
        "fecha_vinculacion": "2021-01-10",
    }
    data.update(overrides)
    return data


class InstructorModelTests(TestCase):
    # 1ra prueba
    def test_nombre_completo(self):
        instructor = Instructor.objects.create(**instructor_data())
        self.assertEqual(instructor.nombre_completo(), "Diana Suarez")

    # 2da prueba
    def test_str_incluye_especialidad(self):
        instructor = Instructor.objects.create(
            **instructor_data(numero_documento="90020002", correo="str@example.com")
        )
        self.assertEqual(str(instructor), "Diana Suarez - Desarrollo Web")


class InstructorFormTests(TestCase):
    # 3ra prueba
    def test_form_valido(self):
        form = InstructorForm(data=instructor_data())
        self.assertTrue(form.is_valid())

    # 4ta prueba
    def test_form_rechaza_documento_no_numerico(self):
        form = InstructorForm(
            data=instructor_data(
                numero_documento="ABC123",
                correo="doc.invalido@example.com",
            )
        )
        self.assertFalse(form.is_valid())
        self.assertIn("numero_documento", form.errors)

    # 5ta prueba
    def test_form_rechaza_telefono_no_numerico(self):
        form = InstructorForm(
            data=instructor_data(
                numero_documento="90020003",
                telefono="300-ABCD",
                correo="tel.invalido@example.com",
            )
        )
        self.assertFalse(form.is_valid())
        self.assertIn("telefono", form.errors)


class InstructorViewTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.instructor = Instructor.objects.create(
            **instructor_data(numero_documento="90020004", correo="view@example.com")
        )

    # 6ta prueba
    def test_main_view_responde_200(self):
        request = self.factory.get("/")
        response = main(request)
        self.assertEqual(response.status_code, 200)

    # 7ma prueba
    def test_lista_instructores_muestra_total(self):
        request = self.factory.get("/instructores/")
        response = instructores(request)
        self.assertEqual(response.status_code, 200)
        self.assertIn("Diana", response.content.decode("utf-8"))

    # 8va prueba
    def test_detalle_instructor_por_parametro_nuevo(self):
        request = self.factory.get(f"/instructores/{self.instructor.id}/")
        response = detalle_instructor(request, instructor_id=self.instructor.id)
        self.assertEqual(response.status_code, 200)
        self.assertIn("Diana", response.content.decode("utf-8"))

    # 9na prueba
    def test_detalle_instructor_por_parametro_legacy(self):
        request = self.factory.get(f"/instructores/details/{self.instructor.id}/")
        response = detalle_instructor(request, id_instructor=self.instructor.id)
        self.assertEqual(response.status_code, 200)
        self.assertIn("Suarez", response.content.decode("utf-8"))

    # 10ma prueba
    def test_detalle_instructor_inexistente_retorna_404(self):
        request = self.factory.get("/instructores/99999/")
        with self.assertRaises(Http404):
            detalle_instructor(request, instructor_id=99999)
