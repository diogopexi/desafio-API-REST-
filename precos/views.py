import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response



api_externa = 'https://testedefensoriapr.pythonanywhere.com/precos'

@api_view(['GET'])
def precos_view(request):
   # return Response({"mensagem": "funcionando!"})
   
   resposta = requests.get(api_externa)
   dados = resposta.json()
   return Response(dados)