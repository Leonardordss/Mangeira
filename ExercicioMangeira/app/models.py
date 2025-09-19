from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from .user_manager import CustomUserManager

# Create your models here.

CATEGORIES = [
    ('OFFICE', 'Escritorio'),
    ('DINNER', 'Jantar'),
    ('LIVING ROOM', 'Sala de Estar'),
    ('CHILDRENS', 'Infantil'),
]

PAYMENTS = [
    ('PIX', 'PIX'),
    ('RECEIPT', 'Boleto'),
    ('CREDIT CARD', 'Cartão de Crédito'),
]

STATUS = [
    ('IN PROCESS', 'Em Processamento'),
    ('PAYMENT APPROVED', 'Pagamento Aprovado'),
    ('INVOICE ISSUED', 'Nota Fiscal Emitida'),
    ('IN PREPARATION', 'Em Preparação'),
    ('SENT', 'Enviado'),
    ('RECEIVED', 'Recebido'),
    ('FAILED PAYMENT', 'Pagamento Reprovado'),
    ('CANCEL', 'Cancelado'),
    ('RETURN REQUEST', 'Solicitação de Devolução'),
    ('IN RETURN', 'Em Devolução'),
    ('RETURNED', 'Devolvido'),
    ('RETURN CANCELED', 'Devolução Cancelada'),
]

class CustomUser(AbstractBaseUser, PermissionsMixin):
    name = models.CharField(max_length=255)
    email = models.EmailField(max_length=255, unique=True)
    cpf = models.CharField(max_length=12, unique=True)
    address_state = models.CharField(max_length=150)
    address_city = models.CharField(max_length=150)
    address_street = models.CharField(max_length=150)
    address_zip_code = models.CharField(max_length=15)
    address_number = models.CharField(max_length=50)
    creation_date = models.DateTimeField(auto_now_add=True)

    #pode acessar tela admin do django ou não
    is_staff = models.BooleanField(default=False)

    #se o usuário está ativo ou não
    is_active = models.BooleanField(default=True) #Confirmação de email do usuario

    #login por email
    USERNAME_FIELD = 'email'

    #o que é obrigatório além do padrão (username, email, password)
    REQUIRED_FIELDS = ['cpf']

    objects = CustomUserManager()

class Piece(models.Model):
    name = models.CharField(max_length=150)
    weight = models.DecimalField(max_digits=6, decimal_places=2)
    length = models.DecimalField(max_digits=6, decimal_places=2)
    width = models.DecimalField(max_digits=6, decimal_places=2)
    height = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=300, null=False, blank=False)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    #quando coloca charfield é estipulado o tamanho do texto. Nesse caso é obrigatorio ter um nome, por isso null=False.
    description = models.TextField(max_length=1000)
    #descrição do filme
    category = models.CharField(max_length=100, choices=CATEGORIES)
    photo = models.TextField()
    classification = models.IntegerField()
    pieces = models.ManyToManyField(Piece) #ManyToMany significa muitas peças. Muitos para Muitos

    def __str__(self):
        return self.name

class CreditCardInfo(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    card_number = models.CharField(max_length=19)  #Nao esta criptografado
    expiration_date = models.DateField()
    cardholder_name = models.CharField(max_length=255)
    security_code = models.CharField(max_length=3)

    def __str__(self):
        # Retorna uma descrição com o nome do titular e a data de validade, mas sem expor o número do cartão
        return f"Cartão de {self.cardholder_name} (Expira em: {self.expiration_date.strftime('%m/%y')})"
    
class Request(models.Model):
    user_FK = models.ForeignKey(CustomUser, related_name='request_user_FK', on_delete=models.CASCADE)
    total_value = models.DecimalField(max_digits=6, decimal_places=2)
    desc_value = models.DecimalField(max_digits=6, decimal_places=2)
    payments = models.CharField(max_length=100, choices=PAYMENTS)
    status = models.CharField(max_length=100, choices=STATUS)
    code = models.CharField(max_length=10, unique=True)
    products = models.ManyToManyField(Product, related_name='requests')

    def __str__(self):
        # Retorna o código do pedido e o status atual, facilitando a identificação
        return f"Pedido {self.code} - {self.status}"

    


