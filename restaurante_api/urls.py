from django.urls import path
from .views import (listar_criar_fornecedor, listar_criar_categoria, listar_criar_ingrediente, listar_criar_funcionario, listar_criar_mesa,
                        listar_criar_cliente, listar_criar_compra, listar_criar_produto, listar_criar_pedido, listar_criar_pagamento, listar_criar_produto_ingrediente, listar_criar_item_pedido,
                        listar_atualizar_deletar_fornecedor, listar_atualizar_deletar_categoria, listar_atualizar_deletar_ingrediente, listar_atualizar_deletar_funcionario, listar_atualizar_deletar_mesa,
                        listar_atualizar_deletar_cliente, listar_atualizar_deletar_compra, listar_atualizar_deletar_produto, listar_atualizar_deletar_pedido, listar_atualizar_deletar_pagamento, listar_atualizar_deletar_produto_ingrediente, listar_atualizar_deletar_item_pedido)


urlpatterns = [
    path('fornecedores/', listar_criar_fornecedor, name='listar_criar_fornecedor'),
    path('fornecedores/<int:id>/', listar_atualizar_deletar_fornecedor, name='listar_atualizar_deletar_fornecedor'),



    path('categorias/', listar_criar_categoria, name='listar_criar_categoria'),
    path('categorias/<int:id>/', listar_atualizar_deletar_categoria, name='listar_atualizar_deletar_categoria'),



    path('ingredientes/', listar_criar_ingrediente, name='listar_criar_ingrediente'),
    path('ingredientes/<int:id>/', listar_atualizar_deletar_ingrediente, name='listar_atualizar_deletar_ingrediente'),



    path('funcionarios/', listar_criar_funcionario, name='listar_criar_funcionario'),
    path('funcionarios/<int:id>/', listar_atualizar_deletar_funcionario, name='listar_atualizar_deletar_funcionario'),



    path('mesas/', listar_criar_mesa, name='listar_criar_mesa'),
    path('mesas/<int:id>/', listar_atualizar_deletar_mesa, name='listar_atualizar_deletar_mesa'),



    path('clientes/', listar_criar_cliente, name='listar_criar_cliente'),
    path('clientes/<int:id>/', listar_atualizar_deletar_cliente, name='listar_atualizar_deletar_cliente'),



    path('compras/', listar_criar_compra, name='listar_criar_compra'),
    path('compras/<int:id>/', listar_atualizar_deletar_compra, name='listar_atualizar_deletar_compra'),



    path('produtos/', listar_criar_produto, name='listar_criar_produto'),
    path('produtos/<int:id>/', listar_atualizar_deletar_produto, name='listar_atualizar_deletar_produto'),



    path('pedidos/', listar_criar_pedido, name='listar_criar_pedido'),
    path('pedidos/<int:id>/', listar_atualizar_deletar_pedido, name='listar_atualizar_deletar_pedido'),



    path('pagamentos/', listar_criar_pagamento, name='listar_criar_pagamento'),
    path('pagamentos/<int:id>/', listar_atualizar_deletar_pagamento, name='listar_atualizar_deletar_pagamento'),



    path('produto_ingredientes/', listar_criar_produto_ingrediente, name='listar_criar_produto_ingrediente'),
    path('produto_ingredientes/<int:id>/', listar_atualizar_deletar_produto_ingrediente, name='listar_atualizar_deletar_produto_ingrediente'),



    path('item_pedidos/', listar_criar_item_pedido, name='listar_criar_item_pedido'),
    path('item_pedidos/<int:id>/', listar_atualizar_deletar_item_pedido, name='listar_atualizar_deletar_item_pedido'),
]
