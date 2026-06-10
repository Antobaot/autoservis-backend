from flask import Flask, jsonify, request
from extensions import db, migrate
from flask_cors import CORS
from sqlalchemy import or_
from datetime import datetime

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/autoservis_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate.init_app(app, db)

from models import Vlasnik, Vozilo, Mehanicar, Servis


@app.route('/')
def index():
    return "Početna - Autoservis API"


@app.route('/vlasnici', methods=['GET'])
def vlasnici():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 5, type=int)
    q = request.args.get('q', '', type=str)

    upit = Vlasnik.query

    if q:
        pojam = f"%{q}%"
        upit = upit.filter(or_(
            Vlasnik.ime.ilike(pojam),
            Vlasnik.prezime.ilike(pojam),
            Vlasnik.email.ilike(pojam)
        ))

    paginacija = upit.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

    return jsonify({
        "items": [v.to_dict() for v in paginacija.items],
        "page": paginacija.page,
        "pages": paginacija.pages,
        "total": paginacija.total
    })


@app.route('/vlasnici-dropdown', methods=['GET'])
def vlasnici_dropdown():
    svi_vlasnici = Vlasnik.query.all()
    return jsonify([{
        "title": v.ime + " " + v.prezime,
        "value": v.id
    } for v in svi_vlasnici])


@app.route('/vlasnici/<id>', methods=['GET'])
def dohvati_vlasnika(id):
    vlasnik = Vlasnik.query.filter_by(id=id).first()
    return jsonify(vlasnik.to_dict()) if vlasnik else ({'error': 'Nije pronađen'}, 404)


@app.route('/vlasnici', methods=['POST'])
def novi_vlasnik():
    data = request.get_json()

    vlasnik = Vlasnik(
        ime=data.get('ime'),
        prezime=data.get('prezime'),
        telefon=data.get('telefon'),
        email=data.get('email')
    )

    db.session.add(vlasnik)
    db.session.commit()

    return "Uspješno dodano."


@app.route('/vlasnici/<id>', methods=['DELETE'])
def izbrisi_vlasnika(id):
    vlasnik = Vlasnik.query.filter_by(id=id).first()

    if vlasnik:
        db.session.delete(vlasnik)
        db.session.commit()
        return "Izbrisano"

    return "Nije pronađeno", 404


@app.route('/vlasnici/<id>', methods=['PUT'])
def uredi_vlasnika(id):
    vlasnik = Vlasnik.query.filter_by(id=id).first()

    if not vlasnik:
        return "Nije pronađeno", 404

    data = request.get_json()

    vlasnik.ime = data.get('ime')
    vlasnik.prezime = data.get('prezime')
    vlasnik.telefon = data.get('telefon')
    vlasnik.email = data.get('email')

    db.session.commit()

    return "Napravljene promjene"


@app.route('/vozila', methods=['GET'])
def vozila():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 5, type=int)
    q = request.args.get('q', '', type=str)

    upit = Vozilo.query.outerjoin(Vlasnik, Vozilo.vlasnik_id == Vlasnik.id)

    if q:
        pojam = f"%{q}%"
        upit = upit.filter(or_(
            Vozilo.marka.ilike(pojam),
            Vozilo.model.ilike(pojam),
            Vozilo.registracija.ilike(pojam),
            Vlasnik.ime.ilike(pojam),
            Vlasnik.prezime.ilike(pojam)
        ))

    upit = upit.order_by(Vozilo.id)
    paginacija = upit.paginate(page=page, per_page=per_page, error_out=False)

    if page > paginacija.pages and paginacija.pages > 0:
        paginacija = upit.paginate(page=paginacija.pages, per_page=per_page, error_out=False)


    return jsonify({
        "items": [vozilo.to_dict() for vozilo in paginacija.items],
        "page": paginacija.page,
        "per_page": paginacija.per_page,
        "total": paginacija.total,
        "pages": paginacija.pages

    })


@app.route('/vozila/<id>', methods=['GET'])
def dohvati_vozilo(id):
    vozilo = Vozilo.query.filter_by(id=id).first()
    return jsonify(vozilo.to_dict()) if vozilo else ({'error': 'Nije pronađen'}, 404)


@app.route('/vozila', methods=['POST'])
def novo_vozilo():
    data = request.get_json()

    vozilo = Vozilo(
        marka=data.get('marka'),
        model=data.get('model'),
        godina=data.get('godina'),
        registracija=data.get('registracija'),
        vlasnik_id=data.get('vlasnik_id')
    )

    db.session.add(vozilo)
    db.session.commit()

    return "Uspješno dodano."


@app.route('/vozila/<id>', methods=['DELETE'])
def izbrisi_vozilo(id):
    vozilo = Vozilo.query.filter_by(id=id).first()

    if vozilo:
        db.session.delete(vozilo)
        db.session.commit()
        return "Izbrisano"

    return "Nije pronađeno", 404


@app.route('/vozila/<id>', methods=['PUT'])
def uredi_vozilo(id):
    vozilo = Vozilo.query.filter_by(id=id).first()

    if not vozilo:
        return "Nije pronađeno", 404

    data = request.get_json()

    vozilo.marka = data.get('marka')
    vozilo.model = data.get('model')
    vozilo.godina = data.get('godina')
    vozilo.registracija = data.get('registracija')
    vozilo.vlasnik_id = data.get('vlasnik_id')

    db.session.commit()

    return "Napravljene promjene"


@app.route('/mehanicari', methods=['GET'])
def mehanicari():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 5, type=int)
    q = request.args.get('q', '', type=str)

    upit = Mehanicar.query

    if q:
        pojam = f"%{q}%"
        upit = upit.filter(or_(
            Mehanicar.ime.ilike(pojam),
            Mehanicar.prezime.ilike(pojam),
            Mehanicar.telefon.ilike(pojam)
        ))

    paginacija = upit.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

    return jsonify({
        "items": [m.to_dict() for m in paginacija.items],
        "page": paginacija.page,
        "pages": paginacija.pages,
        "total": paginacija.total
    })


@app.route('/mehanicari-dropdown', methods=['GET'])
def mehanicari_dropdown():
    svi_mehanicari = Mehanicar.query.all()
    return jsonify([{
        "title": m.ime + " " + m.prezime,
        "value": m.id
    } for m in svi_mehanicari])


@app.route('/mehanicari/<id>', methods=['GET'])
def dohvati_mehanicara(id):
    mehanicar = Mehanicar.query.filter_by(id=id).first()
    return jsonify(mehanicar.to_dict()) if mehanicar else ({'error': 'Nije pronađen'}, 404)


@app.route('/mehanicari', methods=['POST'])
def novi_mehanicar():
    data = request.get_json()

    mehanicar = Mehanicar(
        ime=data.get('ime'),
        prezime=data.get('prezime'),
        telefon=data.get('telefon')
    )

    db.session.add(mehanicar)
    db.session.commit()

    return "Uspješno dodano."


@app.route('/mehanicari/<id>', methods=['DELETE'])
def izbrisi_mehanicara(id):
    mehanicar = Mehanicar.query.filter_by(id=id).first()

    if mehanicar:
        db.session.delete(mehanicar)
        db.session.commit()
        return "Izbrisano"

    return "Nije pronađeno", 404


@app.route('/mehanicari/<id>', methods=['PUT'])
def uredi_mehanicara(id):
    mehanicar = Mehanicar.query.filter_by(id=id).first()

    if not mehanicar:
        return "Nije pronađeno", 404

    data = request.get_json()

    mehanicar.ime = data.get('ime')
    mehanicar.prezime = data.get('prezime')
    mehanicar.telefon = data.get('telefon')

    db.session.commit()

    return "Napravljene promjene"


@app.route('/servisi', methods=['GET'])
def servisi():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 5, type=int)
    q = request.args.get('q', '', type=str)

    upit = Servis.query.outerjoin(Vozilo, Servis.vozilo_id == Vozilo.id).outerjoin(
        Mehanicar, Servis.mehanicar_id == Mehanicar.id
    )

    if q:
        pojam = f"%{q}%"
        upit = upit.filter(or_(
            Servis.opis.ilike(pojam),
            Vozilo.marka.ilike(pojam),
            Vozilo.model.ilike(pojam),
            Mehanicar.ime.ilike(pojam),
            Mehanicar.prezime.ilike(pojam)
        ))

    paginacija = upit.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

    return jsonify({
        "items": [s.to_dict() for s in paginacija.items],
        "page": paginacija.page,
        "pages": paginacija.pages,
        "total": paginacija.total
    })

@app.route('/servisi/<id>', methods=['GET'])
def dohvati_servis(id):
    servis = Servis.query.filter_by(id=id).first()
    return jsonify(servis.to_dict()) if servis else ({'error': 'Nije pronađen'}, 404)


@app.route('/servisi', methods=['POST'])
def novi_servis():
    data = request.get_json()

    datum = datetime.strptime(data.get('datum'), '%Y-%m-%d').date()

    servis = Servis(
        datum=datum,
        opis=data.get('opis'),
        cijena=data.get('cijena'),
        vozilo_id=data.get('vozilo_id'),
        mehanicar_id=data.get('mehanicar_id')
    )

    db.session.add(servis)
    db.session.commit()

    return "Uspješno dodano."


@app.route('/servisi/<id>', methods=['DELETE'])
def izbrisi_servis(id):
    servis = Servis.query.filter_by(id=id).first()

    if servis:
        db.session.delete(servis)
        db.session.commit()
        return "Izbrisano"

    return "Nije pronađeno", 404


@app.route('/servisi/<id>', methods=['PUT'])
def uredi_servis(id):
    servis = Servis.query.filter_by(id=id).first()

    if not servis:
        return "Nije pronađeno", 404

    data = request.get_json()

    servis.datum = datetime.strptime(data.get('datum'), '%Y-%m-%d').date()
    servis.opis = data.get('opis')
    servis.cijena = data.get('cijena')
    servis.vozilo_id = data.get('vozilo_id')
    servis.mehanicar_id = data.get('mehanicar_id')

    db.session.commit()

    return "Napravljene promjene"
@app.route('/dashboard', methods=['GET'])
def dashboard():
    broj_vlasnika = Vlasnik.query.count()
    broj_vozila = Vozilo.query.count()
    broj_mehanicara = Mehanicar.query.count()
    broj_servisa = Servis.query.count()

    ukupna_cijena_servisa = db.session.query(db.func.sum(Servis.cijena)).scalar() or 0
    prosjecna_cijena_servisa = db.session.query(db.func.avg(Servis.cijena)).scalar() or 0

    return jsonify({
        "broj_vlasnika": broj_vlasnika,
        "broj_vozila": broj_vozila,
        "broj_mehanicara": broj_mehanicara,
        "broj_servisa": broj_servisa,
        "ukupna_cijena_servisa": ukupna_cijena_servisa,
        "prosjecna_cijena_servisa": round(prosjecna_cijena_servisa, 2)
    })

if __name__ == '__main__':
    app.run(debug=True)