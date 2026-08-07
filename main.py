from pprint import pprint #deixa o texto bonito

dinheiro = [200.00, 100.00, 50.00, 20.00, 10.00, 5.00, 2.00, 1.00, 0.50, 0.25, 0.10, 0.05, 0.01] #lista de notas/dinheiro

def calcular_troco(valor_da_compra, valor_pago): #definimos a funcao principal (calcular troco)

    if valor_da_compra <= 0 or valor_pago <= 0:
        return {"status": False, "Mensagem": "Voce é burro?"}
    
    elif valor_pago < valor_da_compra:
        return {"status": False, "Mensagem": f"Falta R${valor_da_compra - valor_pago}"} # o f diz que tudo o que estiver dentro das chaves é para ser calculado
    
    else:
        troco_inicial = valor_pago - valor_da_compra
        troco = troco_inicial
        detalhamento = [] # lista (detalhamento)

    
    for nota in dinheiro:
            qtd = int (troco // nota) # int = numero inteiro
            if qtd > 0:
                detalhamento.append({"valor": nota, "quantidade": qtd}) # append joga o que a gente escreveu pra dentro da lista que antecede o append, nesse caso a lista detalhamento
                troco = round (troco % nota, 2) 
#Round serve para arredondar um número, recebendo o valor numérico e, de forma opcional, a quantidade de casas decimais desejada. Se o segundo argumento for omitido, ela arredonda para o número inteiro mais próximo.
    
    return {
         "Status": True,
         "Resumo": {
              "Total da Compra": valor_da_compra,
              "Valor pago": valor_pago,
              "Troco": troco_inicial
              },
            "Detalhes do Troco": detalhamento
            }

resultado = calcular_troco(500, 0.10)

pprint(resultado, sort_dicts=False) # biblioteca do python, peguei na Internet
