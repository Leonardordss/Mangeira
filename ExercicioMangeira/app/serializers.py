from rest_framework import serializers
from .models import *

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
       model = Product
       fields = '__all__'
  

class PieceSerializer(serializers.ModelSerializer):
    class Meta:
       model = Piece
       fields = '__all__'
    

class RequestSerializer(serializers.ModelSerializer):
    class Meta:
       model = Request
       fields = '__all__'
      

class CreditCardInfoSerializer(serializers.ModelSerializer):
    class Meta:
       model = CreditCardInfo
       fields = '__all__'
       