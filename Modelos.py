class Estudante:
    def __init__(self, matricula: str, nome: str):
        self.matricula = matricula
        self.nome = nome
        self.__notas: list[float] = []

    def adicionarNota(self, nota: float):
        if nota < 0 or nota > 10:
            raise ValueError("A nota deve estar entre 0 e 10")
        else:
            self.__notas.append(nota)
    def calcularMedia(self) -> float:
       if len(self.__notas) == 0:
           return 0
       else:
           return sum(self.__notas) / len(self.__notas)

    def situacao(self) -> str:
        if len(self.__notas) == 0:
            return "Sem notas"
        media = self.calcularMedia()
        if media >= 7:
            return "Aprovado"
        if media >= 5:
            return "Recuperação"
        return "Reprovado"

    def __str__(self) -> str:
        return f"Matricula: {self.matricula}, Nome: {self.nome}, Média: {self.calcularMedia():.2f}, Situacao: {self.situacao()}"

class SistemaAcademico:
    def __init__(self):
        self.__estudantes: list[Estudante] = []

    def cadastrarEstudante(self, matricula :str , nome :str) -> Estudante:
        matricula_limpa = matricula.strip()
        nome_limpo = nome.strip()

        if not matricula_limpa or not nome_limpo:
            raise ValueError("Matrícula e nome não podem ficar em branco.")


        try:
            self.buscar_por_matricula(matricula_limpa)

            raise ValueError("Matrícula já cadastrada.")
        except LookupError:

            pass

        novo_estudante = Estudante(matricula_limpa, nome_limpo)
        self.__estudantes.append(novo_estudante)
        return novo_estudante

    def buscar_por_matricula(self, matricula: str) -> Estudante:
        for estudante in self.__estudantes:
            if estudante.matricula == matricula:
                return estudante
        raise LookupError("Estudante inexistente.")

    def registrarNota(self, nota : float, matricula:str ) -> None:
        estudante = self.buscar_por_matricula(matricula)
        estudante.adicionarNota(nota)

    def listarEstudantes(self) -> list[Estudante]:
        return list(self.__estudantes)








