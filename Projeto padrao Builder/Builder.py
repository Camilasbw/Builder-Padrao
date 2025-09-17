class Pizza:
    def __init__(self):
        self.ingredientes = []  # Lista para armazenar os ingredientes da pizza
        self.borda = ""         # Tipo de borda
        self.queijo = False     # Flag para indicar se tem queijo ou não

    def __str__(self):
        # Método especial para transformar a pizza em uma string
        ingredientes_str = ", ".join(self.ingredientes) if self.ingredientes else "sem ingredientes"
        queijo_str = "com queijo" if self.queijo else "sem queijo"
        return f"Pizza {queijo_str}, com borda {self.borda} e ingredientes: {ingredientes_str}"

class ConstrutorPizza:
    def __init__(self):
        self.pizza = Pizza()

    def adicionar_ingrediente(self, ingrediente):
        self.pizza.ingredientes.append(ingrediente)
        return self

    def definir_borda(self, tipo_borda):
        self.pizza.borda = tipo_borda
        return self

    def adicionar_queijo(self):
        self.pizza.queijo = True
        return self

    def construir(self):
        return self.pizza

# Chef / atua como um "Diretor" no padrão Builder
class Chef:
    def fazer_margherita(self, construtor):
        # Usa o construtor para fazer uma pizza margherita pré-definida
        return (construtor.adicionar_ingrediente("Tomate")
                         .adicionar_ingrediente("Manjericão")
                         .adicionar_queijo()
                         .definir_borda("Fina")
                         .construir())
              
# Exemplo usando o Chef / pizza pré-definida
print("*Pizza do Chef*")
chef = Chef()
pizza_margherita = chef.fazer_margherita(ConstrutorPizza())
print(pizza_margherita)

# Exemplo de uso / pizza personalizada
print("\n*Pedido Personalizado*")
construtor = ConstrutorPizza()
minha_pizza = (construtor.adicionar_ingrediente("Cogumelos")
                          .adicionar_queijo()
                          .definir_borda("Grossa")
                          .construir())
print(minha_pizza)
