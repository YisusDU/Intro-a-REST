# Práctica m61

## ¿Qué tal practicar?

**Objetivo**

El objetivo de esta actividad es que implementes los diferentes métodos HTTP en una API REST

**Paso a paso:**

* Usa de referencia la API desarrollada en los videos del módulo y la implementación de los métodos con los prints.
* Implementa todos los métodos que puedas para la API, haciendo cambios reales en un modelo que esté almacenado en la Base de Datos.
* Recuerda usar los métodos correctamente:
  * POST – Crear
  * GET – Consultar o listar
  * PUT – Actualizar
  * DELETE - Borrar
* Realiza distintas pruebas para asegurarte que cada método que creaste funciona como se espera.
* Añade el código de tu proyecto de Github con el nombre “Intro a REST”.
* En un archivo de Word pon el link a tu repositorio y copia y pega el código que creaste en VSCode.

**¿Cómo presentar su entrega?**

Un Word con los siguientes puntos:

* Link a tu repositorio de Github con el Jupyter Notebook
* Copia y pega tu código en el archivo de Word

**Tiempo estimado de resolución: **60 minutos

---



## Comenzando

Lo primero fue ejecutar el entorno virtual e intalarle las dependencias, nótese que instalamos djangorest aparte porque olvidé agregarlo a los requerimientos, lo agregué después de instalarlo, así que será más sencillo la proxima vez

```
python -m venv .venv
.\.venv\Scripts\activate
pip -r install requirements.txt
pip install djangorestframework
```

Con los requerimientos intalados, cambiamos a la carpeta del ecomerce_project y creamos una nueva app llamada api:

```
python manage.py startapp api
```

### ecommerce_project\ecommerce_project\settings.py

Ahora registramos la nueva app en las apps instaladas de config:

```python

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "api", # <--- here we add the new app
    "address",
    "billing_profile",
    "cart",
    "order",
    "product"
]
```

### ecommerce_project\api\views.py

Para esta actividad practicaremos con el modelo de productos, así que comenzamos por importar ese modelo y definir las bases para la vista de la api

```python
from django.shortcuts import render
from rest_framework import views #<-- import views
from rest_framework.response import Response #<-- import Response

from product.models import Product #<-- import the model

class ProductAPIView(views.APIView):
    def get(self, request):
        content = {
            "Prueba del método GET": "Funciona",
        }
        return Response(content)
  
    def post(self, request):
        content = {
            "Prueba del método POST": "Funciona",
        }
        return Response(content)
  
    def put(self, request):
        content = {
            "Prueba del método PUT": "Funciona",
        }
        return Response(content)
  
    def patch(self, request):
        content = {
            "Prueba del método PATCH": "Funciona",
        }
        return Response(content)
  
    def delete(self, request):
        content = {
            "Prueba del método DELETE": "Funciona",
        }
        return Response(content)

```

### ecommerce_project\api\urls.py

Ahora crearemos los paths locales, pero para ello, es necesario crear un archivo de urls,py

```python
from django.urls import path
from .views import ProductAPIView

urlpatterns = [
    path("", ProductAPIView.as_view(), name="product-api"),
]
```

### ecommerce_project\ecommerce_project\urls.py

Añadimos las rutas locales a las rutas globales, procurando añadir la versión de la api:

```python
urlpatterns = [
    path("admin/", admin.site.urls),
    path("sales/", include("sales.urls")),
    path("register/", include("forms.urls")),
    path("products/", include("product.urls")), 
    path("api/v1/", include("api.urls")), # <--- here we include the api urls
]

```

## Pruebas beta

Ahora levantaremos el servidor y con ayuda de postman probaremos que todo está funcionando:

```
python manage.py runserver
```

> Evidencia
>
> Anexo captura de que está funcionando

![Prueba de API con Postman](apitest.png)

## Escalando app

Ahora que sabemos que está funcionando, es momento de interactuar con la base de datos y añadir verdadera funcionalidad a la api, podremos verificar con el admin del navegador:

### ecommerce_project\product\serializers.py

Ahora probaremos a extraer el listado de productos con el método GET, para ello, creamos un seríalizador en la app Product

```python
from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
```

### ecommerce_project\api\views.py

Ahora importamos el serializer en la vista y lo agregamos al método get

```python
from rest_framework import views, status #-- import views and status
from rest_framework.response import Response 

from product.models import Product 
from product.serializers import ProductSerializer 

class ProductAPIView(views.APIView):
    def get(self, request):
        products = Product.objects.all() #<-- get all products
        serializer = ProductSerializer(products, many=True) #<-- serialize them
        content = {
            "Prueba del método GET": "Funciona",
        }
        context = {
            "estado": content,
            "products": serializer.data, #<-- return the serialized data
        }
     	return Response(context, status=status.HTTP_200_OK)
```

### ecommerce_project\api\views.py

Ahora modificaremos el método post:

```python
def post(self, request):
        # Create a new product
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            content = {
                "Prueba del método POST": "Funciona",
                "product": serializer.data,
            }
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        content = {
                "Prueba del método POST": "No Funciona",
                "errors": serializer.errors,
            }
        return Response(content, status=status.HTTP_400_BAD_REQUEST)
```

### Configuramos Postman:

#### 3.1. Crear Nueva Petición

<pre class="p-0 m-0 rounded-xl"><div class="rt-Box relative"><div class="rt-Flex rt-r-fd-column rt-r-py-1 rt-r-w absolute top-2 z-10 px-[14px]"><div class="rt-Flex rt-r-fd-row rt-r-ai-center rt-r-jc-space-between"><span data-accent-color="gray" class="rt-Text">text</span></div></div><pre><code class="language-text"><span>1. Click en "New" → "HTTP Request"
</span>2. Dale un nombre: "Crear Producto"</code></pre></div></pre>

#### 3.2. Configurar el Método y URL

<pre class="p-0 m-0 rounded-xl"><div class="rt-Box relative"><div class="rt-Flex rt-r-fd-column rt-r-py-1 rt-r-w absolute top-2 z-10 px-[14px]"><div class="rt-Flex rt-r-fd-row rt-r-ai-center rt-r-jc-space-between"><span data-accent-color="gray" class="rt-Text">text</span></div></div><pre><code class="language-text"><span>- Método: POST (selecciona del dropdown)
</span>- URL: http://localhost:8000/api/v1/</code></pre></div></pre>

#### 3.3. Configurar Headers

<pre class="p-0 m-0 rounded-xl"><div class="rt-Box relative"><div class="rt-Flex rt-r-fd-column rt-r-py-1 rt-r-w absolute top-2 z-10 px-[14px]"><div class="rt-Flex rt-r-fd-row rt-r-ai-center rt-r-jc-space-between"><span data-accent-color="gray" class="rt-Text">text</span></div></div><pre><code class="language-text"><span>Click en la pestaña "Headers" y agrega:
</span>
┌──────────────────┬─────────────────────────┬─────┐
│ Key              │ Value                   │ ✓   │
├──────────────────┼─────────────────────────┼─────┤
│ Content-Type     │ application/json        │ ✓   │
└──────────────────┴─────────────────────────┴─────┘</code></pre></div></pre>

#### 3.4. Configurar el Body (Los Datos)

<pre class="p-0 m-0 rounded-xl"><div class="rt-Box relative"><div class="rt-Flex rt-r-fd-column rt-r-py-1 rt-r-w absolute top-2 z-10 px-[14px]"><div class="rt-Flex rt-r-fd-row rt-r-ai-center rt-r-jc-space-between"><span data-accent-color="gray" class="rt-Text">text</span></div></div><pre><code class="language-text"><span>1. Click en la pestaña "Body"
</span>2. Selecciona "raw"
3. En el dropdown de la derecha, selecciona "JSON"
4. Escribe los datos en formato JSON</code></pre></div></pre>

Para el JSON, agregamos lo siguiente con los campos mínimos:

```json
{
    "title": "POSTman test",
    "slug": "postman-test",
    "description": "Prueba con postman para agregar un producto"
}
```

Y así se vería en Postman:

![Prueba de Post en Postman](posttest.png)

Y verificamos los datos en el admin.

### ecommerce_project\api\views.py

Para el método PUT y delete, es necesario crear otra clase, pues necesitamos recibir el pk en las vistas:

> Nota
>
> Ahora que manejamos dos vistas, en la vista sin pk en la url, manejamos POST y GET, y en la que sí tiene pk, utilizamos PUT,  PATCH, DELETE, tambíem podríamos usar GET, para obtener los detalles de un producto

```python
class ProductAPIModify(views.APIView):
    def get_object(self, pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return None
  
    def put(self, request, pk):
        # Update a product
        product = self.get_object(pk)
        if product is None:
            return Response({
                "success": False,
                "message": f"Producto con ID {pk} no encontrado"
            }, status=status.HTTP_404_NOT_FOUND)
  
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            content = {
                "Prueba del método PUT": "Funciona",
                "product": serializer.data,
            }
            return Response(content, status=status.HTTP_200_OK)
  
        content = {
                "Prueba del método PUT": "No Funciona",
                "errors": serializer.errors,
            }
        return Response(content, status=status.HTTP_400_BAD_REQUEST)
  
```

### ecommerce_project\api\urls.py

Y modificamos las urls.py para recibir el pk:

```python
from django.urls import path
from .views import (
    ProductAPIView, 
    ProductAPIModify
    )

urlpatterns = [
    path("", ProductAPIView.as_view(), name="product-api"),
    path("<int:pk>/", ProductAPIModify.as_view(), name="product-api-modify"),
]
```

En postman, utilizamos una configuración simiar a POST, pero agregamos en la url el pk, y modificamos el JSON

![Prueba de Put con Postaman](puttest.png)

### ecommerce_project\api\views.py

Y por último el delete:

```python
 def delete(self, request, pk):
        # Delete a product
        product = self.get_object(pk)
        if not product:
            return Response({
                "success": False,
                "message": f"Producto con ID {pk} no encontrado"
            }, status=status.HTTP_404_NOT_FOUND)
      
        product_name = product.title
        product.delete()
        content = {
            "Prueba del método DELETE": "Funciona",
            "product": f"El producto {product_name} ha sido eliminado",
        }
        return Response(content, status=status.HTTP_200_OK)
```

![Prueba de Delete con Postman](deletetest.png)

## Observaciones finales

Esta es solo una pequeña práctica, en producción seguramente hay que ser más robustos añadiendo quizá valiaciones especiales en el serializador o utilizando bloques try except en cada método.
