from extensions import db

class Vlasnik(db.Model):
    __tablename__ = "vlasnici"

    id = db.Column(db.Integer, primary_key=True)
    ime = db.Column(db.String(100), nullable=False)
    prezime = db.Column(db.String(100), nullable=False)
    telefon = db.Column(db.String(50), nullable=True)
    email = db.Column(db.String(100), nullable=False)
    vozila = db.relationship("Vozilo", backref="vlasnik_veza", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "ime": self.ime,
            "prezime": self.prezime,
            "telefon": self.telefon,
            "email": self.email
        }


class Vozilo(db.Model):
    __tablename__ = "vozila"

    id = db.Column(db.Integer, primary_key=True)
    marka = db.Column(db.String(100), nullable=False)
    model = db.Column(db.String(100), nullable=False)
    godina = db.Column(db.Integer, nullable=True)
    registracija = db.Column(db.String(50), nullable=False)

    vlasnik_id = db.Column(db.Integer, db.ForeignKey("vlasnici.id"), nullable=True)


    servisi = db.relationship("Servis", backref="vozilo_veza", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "marka": self.marka,
            "model": self.model,
            "godina": self.godina,
            "registracija": self.registracija,
            "vlasnik_id": self.vlasnik_id,
            "vlasnik_puno_ime": f"{self.vlasnik_veza.ime} {self.vlasnik_veza.prezime}" if self.vlasnik_veza else ""
        }


class Mehanicar(db.Model):
    __tablename__ = "mehanicari"

    id = db.Column(db.Integer, primary_key=True)
    ime = db.Column(db.String(100), nullable=False)
    prezime = db.Column(db.String(100), nullable=False)
    telefon = db.Column(db.String(50), nullable=True)

    servisi = db.relationship("Servis", backref="mehanicar_veza", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "ime": self.ime,
            "prezime": self.prezime,
            "telefon": self.telefon
        }


class Servis(db.Model):
    __tablename__ = "termini_servisa"

    id = db.Column(db.Integer, primary_key=True)
    datum = db.Column(db.Date, nullable=False)
    opis = db.Column(db.Text, nullable=True)
    cijena = db.Column(db.Float, nullable=False)

    vozilo_id = db.Column(db.Integer, db.ForeignKey("vozila.id"), nullable=True)
    mehanicar_id = db.Column(db.Integer, db.ForeignKey("mehanicari.id"), nullable=True)

    def to_dict(self):
        datum_str = self.datum.strftime('%Y-%m-%d') if self.datum else None
        return {
            "id": self.id,
            "datum": datum_str,
            "opis": self.opis,
            "cijena": self.cijena,
            "vozilo_id": self.vozilo_id,
            "mehanicar_id": self.mehanicar_id,
            "vozilo_info": f"{self.vozilo_veza.marka} {self.vozilo_veza.model}" if self.vozilo_veza else "",
            "mehanicar_ime": f"{self.mehanicar_veza.ime} {self.mehanicar_veza.prezime}" if self.mehanicar_veza else ""
        }