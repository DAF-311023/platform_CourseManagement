import database as db

class Usuario:
    def __init__(self, id_usuario, nome, email, perfil,ativo,cpf,telefone,data_nascimento):
        self.id              = id_usuario
        self.nome            = nome
        self.email           = email
        self.perfil          = perfil
        self.ativo           = ativo
        self.cpf             = cpf
        self.telefone        = telefone
        self.data_nascimento = data_nascimento

    # @staticmethod
    # def autenticar(email, senha):#Terminar de ajustar essa funç
    #     dados = db.autenticar_usuario(email,senha)
    #     if dados:
    #         id_u, nome, email, perfil = dados
    #         if perfil == 'admin':return Administrador(id_u, nome, email, perfil...)
    #         elif perfil == 'alun':return Aluno(id_u, nome, email, perfil...)
    #         elif perfil == 'prof':return Professor(id_u, nome, email, perfil...)
    #     return None