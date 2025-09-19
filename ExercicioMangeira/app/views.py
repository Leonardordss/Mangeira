from .models import *
from .serializers import *
from rest_framework.viewsets import ModelViewSet

#Essas duas linhas queryset e serializers vai fazer o GET, PUT, POST e DELETE

class ProductView(ModelViewSet):    
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class PieceView(ModelViewSet):    
    queryset = Piece.objects.all()
    serializer_class = PieceSerializer

class RequestView(ModelViewSet):    
    queryset = Request.objects.all()
    serializer_class = RequestSerializer

class CreditCardInfoView(ModelViewSet):    
    queryset = CreditCardInfo.objects.all()
    serializer_class = CreditCardInfoSerializer
