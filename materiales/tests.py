from django.test import TestCase
from django.urls import reverse

from .models import Metal, Piedra


class MaterialesTests(TestCase):
    def setUp(self):
        self.piedra = Piedra.objects.create(
            nombre='Esmeralda',
            tipo=Piedra.Tipo.PRECIOSA,
            descripcion='Verde intenso.',
            activa=True,
        )
        self.metal = Metal.objects.create(
            nombre='Oro 18k',
            tipo=Metal.Tipo.ORO,
            descripcion='Oro amarillo de ley.',
            activo=True,
        )

    def test_str_muestra_nombre_y_tipo_legible(self):
        self.assertEqual(str(self.piedra), 'Esmeralda (Preciosa)')
        self.assertEqual(str(self.metal), 'Oro 18k (Oro)')

    def test_lista_responde_200_y_filtra_por_tipo(self):
        response = self.client.get(reverse('materiales:lista'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Esmeralda')
        self.assertContains(response, 'Oro 18k')

        filtrado = self.client.get(
            reverse('materiales:lista'),
            {'tipo_piedra': Piedra.Tipo.SEMIPRECIOSA},
        )
        self.assertEqual(filtrado.status_code, 200)
        self.assertNotContains(filtrado, 'Esmeralda')

    def test_crud_piedra(self):
        # Detalle 200 y 404
        self.assertEqual(
            self.client.get(
                reverse('materiales:piedra_detalle', kwargs={'pk': self.piedra.pk})
            ).status_code,
            200,
        )
        self.assertEqual(
            self.client.get(
                reverse('materiales:piedra_detalle', kwargs={'pk': 9999})
            ).status_code,
            404,
        )

        # Crear POST válido
        res_crear = self.client.post(
            reverse('materiales:piedra_crear'),
            {
                'nombre': 'Amatista',
                'tipo': Piedra.Tipo.SEMIPRECIOSA,
                'descripcion': 'Tono violeta.',
                'activa': 'on',
            },
        )
        nueva = Piedra.objects.get(nombre='Amatista')
        self.assertRedirects(
            res_crear,
            reverse('materiales:piedra_detalle', kwargs={'pk': nueva.pk}),
        )

        # Editar POST válido
        res_editar = self.client.post(
            reverse('materiales:piedra_editar', kwargs={'pk': nueva.pk}),
            {
                'nombre': 'Amatista Imperial',
                'tipo': Piedra.Tipo.SEMIPRECIOSA,
                'descripcion': 'Actualizada.',
                'activa': 'on',
            },
        )
        self.assertRedirects(
            res_editar,
            reverse('materiales:piedra_detalle', kwargs={'pk': nueva.pk}),
        )
        nueva.refresh_from_db()
        self.assertEqual(nueva.nombre, 'Amatista Imperial')

        # Eliminar GET no borra, POST sí borra
        res_get = self.client.get(
            reverse('materiales:piedra_eliminar', kwargs={'pk': nueva.pk})
        )
        self.assertEqual(res_get.status_code, 200)
        self.assertTrue(Piedra.objects.filter(pk=nueva.pk).exists())

        res_post = self.client.post(
            reverse('materiales:piedra_eliminar', kwargs={'pk': nueva.pk})
        )
        self.assertRedirects(res_post, reverse('materiales:lista'))
        self.assertFalse(Piedra.objects.filter(pk=nueva.pk).exists())

    def test_crud_metal(self):
        # Crear POST válido
        res_crear = self.client.post(
            reverse('materiales:metal_crear'),
            {
                'nombre': 'Plata 925',
                'tipo': Metal.Tipo.PLATA,
                'descripcion': 'Plata esterlina.',
                'activo': 'on',
            },
        )
        nuevo = Metal.objects.get(nombre='Plata 925')
        self.assertRedirects(
            res_crear,
            reverse('materiales:metal_detalle', kwargs={'pk': nuevo.pk}),
        )

        # Crear POST inválido (nombre de 1 letra)
        res_inv = self.client.post(
            reverse('materiales:metal_crear'),
            {
                'nombre': 'A',
                'tipo': Metal.Tipo.ORO,
                'descripcion': '',
                'activo': 'on',
            },
        )
        self.assertEqual(res_inv.status_code, 200)
        self.assertContains(res_inv, 'al menos 2 caracteres')

        # Editar POST válido
        res_editar = self.client.post(
            reverse('materiales:metal_editar', kwargs={'pk': nuevo.pk}),
            {
                'nombre': 'Plata Ley 925',
                'tipo': Metal.Tipo.PLATA,
                'descripcion': 'Brillo espejo.',
                'activo': 'on',
            },
        )
        self.assertRedirects(
            res_editar,
            reverse('materiales:metal_detalle', kwargs={'pk': nuevo.pk}),
        )
        nuevo.refresh_from_db()
        self.assertEqual(nuevo.nombre, 'Plata Ley 925')

        # Eliminar POST borra
        res_del = self.client.post(
            reverse('materiales:metal_eliminar', kwargs={'pk': nuevo.pk})
        )
        self.assertRedirects(res_del, reverse('materiales:lista'))
        self.assertFalse(Metal.objects.filter(pk=nuevo.pk).exists())
