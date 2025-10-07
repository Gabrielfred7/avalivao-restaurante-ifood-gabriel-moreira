class Restaurante:
    def __init__(self, nome):
        self.nome = nome
        self.avaliacoes = []
    
    def adicionar_avaliacao(self, nota):
        if 0 <= nota <= 10:
            self.avaliacoes.append(nota)
        else:
            print(f"⚠️  Nota {nota} inválida para {self.nome}. Deve ser entre 0 e 10.")
    
    def calcular_media(self):
        if not self.avaliacoes:
            return 0.0
        return sum(self.avaliacoes) / len(self.avaliacoes)
    
    def verificar_avaliacao(self):
        media = self.calcular_media()
        return "Bem avaliado" if media >= 7.0 else "Mal avaliado"
    
    def exibir_relatorio(self):
        media = self.calcular_media()
        situacao = self.verificar_avaliacao()
        
        print(f"Restaurante: {self.nome}")
        print(f"Média: {media:.2f}")
        print(f"Situação: {situacao}")
        print(f"Total de avaliações: {len(self.avaliacoes)}")
        print("-" * 40)

def main():
    print("SISTEMA DE AVALIAÇÃO IFOOD")
    print("=" * 50)

    restaurantes = [
        Restaurante("Pizza Boa"),
        Restaurante("Lanche Popular"),
        Restaurante("Sushi Prime"),
        Restaurante("Casa da Massa")
    ]
    
    restaurantes[0].avaliacoes = [8.5, 9.0, 7.5, 8.0, 9.5]  # Pizza Boa
    restaurantes[1].avaliacoes = [6.0, 5.5, 7.0, 6.5, 5.0]  # Lanche Popular
    restaurantes[2].avaliacoes = [9.0, 8.5, 9.5, 10.0, 8.0] # Sushi Prime
    restaurantes[3].avaliacoes = [7.0, 7.5, 6.5, 8.0, 7.0]  # Casa da Massa
    
    for restaurante in restaurantes:
        restaurante.exibir_relatorio()

    print("\nESTATÍSTICAS GERAIS:")
    print("=" * 30)
    
    bem_avaliados = 0
    mal_avaliados = 0
    melhor_restaurante = None
    melhor_media = -1
    
    for restaurante in restaurantes:
        media = restaurante.calcular_media()
        situacao = restaurante.verificar_avaliacao()
        
        if situacao == "Bem avaliado":
            bem_avaliados += 1
        else:
            mal_avaliados += 1
        
        if media > melhor_media:
            melhor_media = media
            melhor_restaurante = restaurante.nome
    
    print(f"Total de bem avaliados: {bem_avaliados}")
    print(f"Total de mal avaliados: {mal_avaliados}")
    print(f"Melhor restaurante: {melhor_restaurante} (Média: {melhor_media:.2f})")

if __name__ == "__main__":
    main()