from django.contrib import admin
from .models import Fornecedor, Categoria, Ingrediente, Funcionario, Mesa, Cliente, Pedido, Item_Pedido, Produto, Produto_Ingrediente, Compra, Pagamento
# Register your models here.

admin.site.register(Fornecedor)
admin.site.register(Categoria)
admin.site.register(Ingrediente)
admin.site.register(Funcionario)
admin.site.register(Mesa)
admin.site.register(Cliente)
admin.site.register(Pedido)
admin.site.register(Item_Pedido)
admin.site.register(Produto)
admin.site.register(Produto_Ingrediente)
admin.site.register(Compra)
admin.site.register(Pagamento)

