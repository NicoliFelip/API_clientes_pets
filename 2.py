#SQL_ALCHEMY
#pip install flask_aslalchemy
# permite a conexão da API com o banco de dados
#flack permite a craição de api com python

#importações:
from flask import Flask, Response, request
from flask_sqlalchemy import SQLAlchemy
import json

app = Flask(__name__)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = True
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Senai%40134@127.0.0.1/db_clinica_veterinaria'
mydb = SQLAlchemy(app)

# primeiros passos na POO
class Clientes(mydb.Model):
    __tablename__ = 'tb_clientes'
    id_cliente = mydb.Column(mydb.Integer, primary_key = True)
    nome = mydb.Column(mydb.String(255))
    endereco = mydb.Column(mydb.String(255))
    telefone = mydb.Column(mydb.String(255))

    

    def to_json(self):
        return {
            'id_cliente': self.id_cliente,
            'nome' : self.nome,
            'endereco': self.endereco,
            'telefone' : self.telefone
        }
    

class Pets(mydb.Model):
    __tablename__='tb_pet'
    id_pet= mydb.Column(mydb.Integer, primary_key= True)
    nome= mydb.Column(mydb.String(255))
    tipo= mydb.Column(mydb.String(255))
    raca = mydb.Column(mydb.String(255))
    data_nascimento= mydb.Column(mydb.String(255))
    id_cliente= mydb.Column(mydb.Integer,mydb.ForeignKey('tb_clientes.id_cliente'), nullable=False)
    

    def to_json(self):
        return {
            'id_pet': self.id_pet,
            'nome' : self.nome,
            'tipo': self.tipo,
            'raca' : self.raca, 
            'data_nascimento' : str( self.data_nascimento),
            'id_cliente' : self.id_cliente
        }
    

@app.route('/clientes', methods = ['GET'])
def seleciona_cliente():
    cliente_selecionado = Clientes.query.all()
    cliente_json = [cliente.to_json()
                  for cliente in cliente_selecionado] 
    return gera_resposta(200, 'clientes', cliente_json)

@app.route('/pet', methods = ['GET'])
def seleciona_pet():
    pet_selecionado = Pets.query.all()
    pet_json = [pet.to_json()
                  for pet in pet_selecionado] 
    return gera_resposta(200, pet_json)

# METODO 2 - GET POR ID

@app.route('/clientes/<id_cliente_pam>', methods=['GET'])
def seleciona_cliente_id(id_cliente_pam):
    cliente = Clientes.query.filter_by(id_cliente=id_cliente_pam).first()
    #SELECT * FROM tb_clientes WHERE id_cliente = 5
    cliente_json = cliente.to_json()
    return gera_resposta(200, cliente_json, 'Cliente selecionado')

@app.route('/pet/<id_pet_pam>', methods=['GET'])
def seleciona_pet_id(id_pet_pam):
    pet = Pets.query.filter_by(id_pet=id_pet_pam).first()
    #SELECT * FROM tb_pets WHERE id_pet = 5
    pet_json = pet.to_json()
    return gera_resposta(200, pet_json, 'Cliente selecionado')


# MÉTODO 3 - POST P CLIENTE
@app.route('/cliente', methods= ['POST'])
def criar_cliente():
    requisicao= request.get_json()

    try:
        cliente= Clientes( 
            id_cliente = requisicao['id_cliente'],
            nome= requisicao['nome'],
            endereco= requisicao['endereco'],
            telefone= requisicao['telefone'],
        )

        mydb.session.add(cliente)
        #adiciona ao banco
        mydb.session.commit()
        #salva

        return gera_resposta(201, cliente.to_json(), 'Criado com sucesso!')
    
    except Exception as e:
        print('Erro', e)
        return gera_resposta(400, {}, 'Erro ao cadastrar')

    
@app.route('/clientes/<id_cliente_pam>', methods = ['PUT'])    
def atualiza_cliente(id_cliente_pam):
    cliente = cliente.query.filter_by(id_cliente = id_cliente_pam).first()
    requisicao = request.get_json()

    try: 
        if ('nome' in requisicao):
            cliente.nome = requisicao['nome']
        if ('endereco' in requisicao):
            cliente.endereco = requisicao['endereco']
        if ('telefone' in requisicao):
            cliente.telefone = requisicao['telefone']
        if ('id_cliente' in requisicao):
            cliente.id_cliente = requisicao['id_cliente']

        mydb.session.add(cliente)
        mydb.session.commit()

        return gera_resposta(200, 'cliente atualizado', cliente.to_json())

    except Exception as e:
        print('Erro', e)
        return gera_resposta(400, {}, 'erro seu boroca')


def gera_resposta(status, conteudo, mensagem = False):
    body = {}
    body['Lista de cliente'] = conteudo
    if(mensagem):
        body['mensagem'] = mensagem

    return Response(json.dumps(body), status = status, mimetype = 'application/json')
#dumps converte o dicionario em json
    


# MÉTODO 3 - POST P pet
@app.route('/pet', methods= ['POST'])
def criar_pet():
    requisicao= request.get_json()

    try:
        pet= Pets( 
            id_pet = requisicao['id_pet'],
            nome= requisicao['nome'],            
            tipo= requisicao['tipo'],
            raca= requisicao['raca'],
            data_nascimento= requisicao['data_nascimento'],
            id_cliente= requisicao['id_cliente']
        )

        mydb.session.add(pet)
        #adiciona ao banco
        mydb.session.commit()
        #salva

        return gera_resposta(201, pet.to_json(), 'Criado com sucesso!')
    
    except Exception as e:
        print('Erro', e)
        return gera_resposta(400, {}, 'Erro ao cadastrar')

    
@app.route('/pet/<id_pet_pam>', methods = ['PUT'])    
def atualiza_pet(id_pet_pam):
    pet = Pets.query.filter_by(id_pet = id_pet_pam).first()
    requisicao = request.get_json()

    try: 
        if ('id_pet' in requisicao):
            pet.id_pet = requisicao['id_pet']
        if ('nome' in requisicao):
            pet.nome = requisicao['nome']
        if ('tipo' in requisicao):
            pet.tipo = requisicao['tipo']
        if ('raca' in requisicao):
            pet.raca = requisicao['raca']
        if ('data_nascimento' in requisicao):
            pet.data_nascimento = requisicao['data_nascimento']
        if ('id_cliente' in requisicao):
            pet.id_cliente = requisicao['id_cliente'] 


        mydb.session.add(pet)
        mydb.session.commit()

        return gera_resposta(200, 'pet atualizado', pet.to_json())

    except Exception as e:
        print('Erro', e)
        return gera_resposta(400, {}, 'erro seu boroca')


def gera_resposta(status, conteudo, mensagem = False):
    body = {}
    body['Lista de pet'] = conteudo
    if(mensagem):
        body['mensagem'] = mensagem

    return Response(json.dumps(body), status = status, mimetype = 'application/json')
#dumps converte o dicionario em json

    

app.run(port = 5000, host = 'localhost', debug = True)


