from models.filme_models import filme
from db import db
import json
from flask import make_response

def get_filme():
    filme = filme.query.all()
    response = make_response(
        json.dumps({
            'mensagem': 'lista de filme.',
            'dados': [filme.json()for filme in filme]
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['content-Type'] = 'application/json'
    return response

def create_filme (filme_data):

    if not all(key in filme_data for key in ['título', 'gênero', 'duração','anodelançamento', 'diretor']):
     response = make_response(
         json.dumps ({'mensagem': 'dados invalídos. título, gênero, duração, anodelançamento, diretor e são obrigatórios.'}, ensure_ascii=False),
         400
     )
     response.headers['content-Type'] = 'application/json'
     return response


    novo_filme = filme(
        título= filme_data ["título"],
        gênero= filme_data ['gênero'],
        duração= filme_data ['duração'],
        anodelançamento= filme_data ['anodelançamento'],
        diretor= filme_data ['diretor']
    )

    db.session.add(novo_filme)
    db.session.commit()

    response = make_response(
    json.dumps({
        'mensagem': 'filme cadastrado com sucesso.',
        'filme': novo_filme.json()
    }), ensure_ascii=False, sort_keys=false)

 
    response.headeres['content=Type'] = 'aplication/json'
    return response