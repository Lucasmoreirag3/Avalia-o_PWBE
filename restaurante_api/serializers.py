from rest_framework import serializers
from . models import (Categoria, Ingrediente, Funcionario, Produto, Item_Pedido, Produto_Ingrediente, Compra, Fornecedor, Mesa, Cliente, Pedido, Pagamento)




class PagamentoSerializer (serializers.ModelSerializer):
    class Meta:
        model = Pagamento
        fields = '__all__'


class PedidoSerializer (serializers.ModelSerializer):  
    class Meta:
        model = Pedido
        fields = '__all__'


class Item_PedidoSerializer (serializers.ModelSerializer):
    class Meta:
        model = Item_Pedido
        fields = '__all__'


class ProdutoSerializer (serializers.ModelSerializer):
    class Meta:
        model = Produto
        fields = '__all__'


class Produto_IngredienteSerializer (serializers.ModelSerializer):
    class Meta:
        model = Produto_Ingrediente
        fields = '__all__'


class CompraSerializer (serializers.ModelSerializer):
    class Meta:
        model = Compra
        fields = '__all__'


class FornecedorSerializer (serializers.ModelSerializer):
    class Meta:
        model = Fornecedor
        fields = '__all__'


class IngredienteSerializer (serializers.ModelSerializer):
    class Meta:
        model = Ingrediente
        fields = '__all__'


class FuncionarioSerializer (serializers.ModelSerializer):
    class Meta:
        model = Funcionario
        fields = '__all__'


class ClienteSerializer (serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'


class MesaSerializer (serializers.ModelSerializer):
    class Meta:
        model = Mesa
        fields = '__all__'


class CategoriaSerializer (serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'


       

