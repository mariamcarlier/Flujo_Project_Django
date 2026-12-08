from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Coleccion, Producto


class CatalogoTests(TestCase):
    def setUp(self):
        self.coleccion_oro = Coleccion.objects.create(
            nombre='Solsticio',
            temporada='Verano 2026',
            activa=True,
        )
        self.coleccion_noche = Coleccion.objects.create(
            nombre='Eclipse',
            temporada='Invierno 2026',
            activa=True,
        )
        self.producto_activo = Producto.objects.create(
            coleccion=self.coleccion_oro,
            nombre='Anillo Aura 18k',
            descripcion='Anillo minimalista en oro amarillo.',
            precio=Decimal('480000.00'),
            activo=True,
        )
        self.producto_inactivo = Producto.objects.create(
            coleccion=self.coleccion_noche,
            nombre='Anillo Oculto',
            descripcion='Pieza archivada.',
            precio=Decimal('320000.00'),
            activo=False,
        )

    def test_modelos_str_y_relacion(self):
        self.assertEqual(str(self.coleccion_oro), 'Solsticio')
        self.assertEqual(str(self.producto_activo), 'Anillo Aura 18k ($480000.00)')
        self.assertEqual(self.coleccion_oro.productos.count(), 1)

    def test_lista_responde_200_y_muestra_solo_activos(self):
        response = self.client.get(reverse('catalogo:lista'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Anillo Aura 18k')
        self.assertNotContains(response, 'Anillo Oculto')

    def test_lista_filtra_por_coleccion(self):
        response = self.client.get(
            reverse('catalogo:lista'),
            {'coleccion': self.coleccion_noche.pk},
        )
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'Anillo Aura 18k')

    def test_detalle_responde_200_y_404_si_no_existe(self):
        ok = self.client.get(
            reverse('catalogo:detalle', kwargs={'pk': self.producto_activo.pk})
        )
        self.assertEqual(ok.status_code, 200)
        self.assertContains(ok, 'Anillo Aura 18k')

        no_existe = self.client.get(reverse('catalogo:detalle', kwargs={'pk': 9999}))
        self.assertEqual(no_existe.status_code, 404)

    def test_crear_get_responde_200(self):
        response = self.client.get(reverse('catalogo:crear'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'csrfmiddlewaretoken')

    def test_crear_post_valido_guarda_y_redirige(self):
        response = self.client.post(
            reverse('catalogo:crear'),
            {
                'coleccion': self.coleccion_oro.pk,
                'nombre': 'Anillo Brisa',
                'descripcion': 'Acabado satinado.',
                'precio': '520000.00',
                'imagen_url': '',
                'activo': 'on',
            },
        )
        nuevo = Producto.objects.get(nombre='Anillo Brisa')
        self.assertRedirects(
            response,
            reverse('catalogo:detalle', kwargs={'pk': nuevo.pk}),
        )

    def test_crear_post_con_precio_invalido_no_guarda(self):
        total_antes = Producto.objects.count()
        response = self.client.post(
            reverse('catalogo:crear'),
            {
                'coleccion': self.coleccion_oro.pk,
                'nombre': 'Anillo Precio Cero',
                'descripcion': 'No debe guardarse.',
                'precio': '0.00',
                'imagen_url': '',
                'activo': 'on',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Producto.objects.count(), total_antes)
        self.assertContains(response, 'El precio debe ser mayor que cero.')

    def test_editar_get_precarga_formulario(self):
        response = self.client.get(
            reverse('catalogo:editar', kwargs={'pk': self.producto_activo.pk})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Anillo Aura 18k')
        self.assertContains(response, 'Guardar cambios')

    def test_editar_post_valido_actualiza_y_redirige(self):
        response = self.client.post(
            reverse('catalogo:editar', kwargs={'pk': self.producto_activo.pk}),
            {
                'coleccion': self.coleccion_noche.pk,
                'nombre': 'Anillo Aura Editado',
                'descripcion': 'Descripción actualizada.',
                'precio': '550000.00',
                'imagen_url': '',
                'activo': 'on',
            },
        )
        self.assertRedirects(
            response,
            reverse('catalogo:detalle', kwargs={'pk': self.producto_activo.pk}),
        )
        self.producto_activo.refresh_from_db()
        self.assertEqual(self.producto_activo.nombre, 'Anillo Aura Editado')
        self.assertEqual(self.producto_activo.coleccion, self.coleccion_noche)
        self.assertEqual(self.producto_activo.precio, Decimal('550000.00'))

    def test_editar_post_invalido_no_modifica_producto(self):
        response = self.client.post(
            reverse('catalogo:editar', kwargs={'pk': self.producto_activo.pk}),
            {
                'coleccion': self.coleccion_oro.pk,
                'nombre': 'Anillo Aura 18k',
                'descripcion': 'Intento inválido.',
                'precio': '-10.00',
                'imagen_url': '',
                'activo': 'on',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'El precio debe ser mayor que cero.')
        self.producto_activo.refresh_from_db()
        self.assertEqual(self.producto_activo.precio, Decimal('480000.00'))

    def test_eliminar_get_no_borra_y_muestra_confirmacion(self):
        response = self.client.get(
            reverse('catalogo:eliminar', kwargs={'pk': self.producto_activo.pk})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '¿Eliminar')
        self.assertTrue(Producto.objects.filter(pk=self.producto_activo.pk).exists())

    def test_eliminar_post_borra_y_redirige_a_lista(self):
        response = self.client.post(
            reverse('catalogo:eliminar', kwargs={'pk': self.producto_activo.pk})
        )
        self.assertRedirects(response, reverse('catalogo:lista'))
        self.assertFalse(Producto.objects.filter(pk=self.producto_activo.pk).exists())

    def test_editar_y_eliminar_pk_inexistente_devuelven_404(self):
        self.assertEqual(
            self.client.get(reverse('catalogo:editar', kwargs={'pk': 9999})).status_code,
            404,
        )
        self.assertEqual(
            self.client.post(reverse('catalogo:eliminar', kwargs={'pk': 9999})).status_code,
            404,
        )
