from db import db

class filme(db.Model):
    __tablename__ = 'filme'

    id = db.Column(db.Integer, primary_key=True)
    título:db.Column(db.String(80), nullable=False)
    gênero:db.Column(db.String(80), nullable=False)
    duração:db.Column(db.String(80), nullable=False)
    anodelançamento:db.Column(db.String(80), nullable=False)
    diretor:db.Column(db.String(80), nullable=False)

    

    def json(self):
        return {
            id:self.id,
            título:self.título,
            gênero:self.gênero,
            duração:self.duração,
            anodelançamento:self.anodelançamento,
             diretor:self.diretor,
        }