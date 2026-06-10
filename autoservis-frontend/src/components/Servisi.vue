<template>
  <v-card class="pa-4">
    <v-card-title>Servisi</v-card-title>
<v-card-text>
  <v-row>
  <v-col cols="12" md="4">
    <v-text-field
      label="Datum"
      v-model="datum"
      type="date"
    ></v-text-field>
  </v-col>

  <v-col cols="12" md="4">
    <v-text-field
      label="Cijena"
      v-model="cijena"
      type="number"
    ></v-text-field>
  </v-col>

  <v-col cols="12" md="4">
    <v-select
      label="Mehaničar"
      v-model="mehanicar_id"
      :items="mehanicari"
    ></v-select>
  </v-col>

  <v-col cols="12">
    <v-text-field
      label="Opis"
      v-model="opis"
    ></v-text-field>
  </v-col>

  <v-col cols="12">
    <v-select
      label="Vozilo"
      v-model="vozilo_id"
      :items="vozila"
    ></v-select>
  </v-col>
</v-row>

      <v-btn color="primary" class="mb-5" @click="spremiServis">
        {{ uredjivanje ? 'Spremi promjene' : 'Dodaj servis' }}
      </v-btn>

      <v-btn
        v-if="uredjivanje"
        color="grey"
        class="mb-5 ml-2"
        @click="odustani"
      >
        Odustani
      </v-btn>

      <v-divider class="mb-5"></v-divider>

      <v-text-field
        label="Pretraga"
        v-model="pretraga"
        @keyup="dohvatiServise"
      ></v-text-field>

      <v-table>
        <thead>
        <tr>
          <th>ID</th>
          <th>Datum</th>
          <th>Opis</th>
          <th>Cijena</th>
          <th>Vozilo</th>
          <th>Mehaničar</th>
          <th>Akcije</th>
        </tr>
        </thead>

        <tbody>
        <tr v-for="servis in servisi" :key="servis.id">
          <td>{{ servis.id }}</td>
          <td>{{ servis.datum }}</td>
          <td>{{ servis.opis }}</td>
          <td>{{ servis.cijena }}</td>
          <td>{{ servis.vozilo_info }}</td>
          <td>{{ servis.mehanicar_ime }}</td>
          <td>
            <v-btn
            color="green"
            size="small"
            class="mr-2"
            @click="prikaziDetalje(servis)"
>
            Detalji
            </v-btn>
            <v-btn
              color="blue"
              size="small"
              class="mr-2"
              @click="urediServis(servis)"
            >
              Uredi
            </v-btn>

            <v-btn
              color="red"
              size="small"
              @click="obrisiServis(servis.id)"
            >
              Obriši
            </v-btn>
          </td>
        </tr>
        </tbody>
      </v-table>
      <div class="d-flex justify-center mt-4">
  <v-pagination
    v-model="page"
    :length="pages"
    @update:model-value="dohvatiServise"
  ></v-pagination>
</div>
    </v-card-text>
    <v-snackbar
  v-model="snackbar"
  timeout="3000"
>
  {{ poruka }}
</v-snackbar>
<v-dialog v-model="dialog" max-width="500">
  <v-card>
    <v-card-title>
      Detalji Servisa
    </v-card-title>

    <v-card-text>
      <p><b>ID:</b> {{ detalji.id }}</p>
      <p><b>Datum:</b> {{ detalji.datum }}</p>
      <p><b>Opis:</b> {{ detalji.opis }}</p>
      <p><b>Cijena:</b> {{ detalji.cijena }}</p>
     <p><b>Vozilo:</b> {{ detalji.vozilo_info }}</p>
     <p><b>Mehaničar:</b> {{ detalji.mehanicar_ime }}</p>
    </v-card-text>

    <v-card-actions>
      <v-spacer></v-spacer>

      <v-btn color="primary" @click="dialog = false">
        Zatvori
      </v-btn>
    </v-card-actions>
  </v-card>
</v-dialog>
  </v-card>
</template>

<script setup>
import { ref, onMounted } from 'vue'
const page = ref(1)
const pages = ref(1)
const per_page = ref(5)

const API_URL = 'http://127.0.0.1:5000'

const servisi = ref([])
const vozila = ref([])
const mehanicari = ref([])
const pretraga = ref('')

const datum = ref('')
const opis = ref('')
const cijena = ref('')
const vozilo_id = ref(null)
const mehanicar_id = ref(null)

const uredjivanje = ref(false)
const odabrani_id = ref(null)
const snackbar = ref(false)
const poruka = ref('')
const dialog = ref(false)
const detalji = ref({})

function prikaziDetalje(servis){
  detalji.value = servis
  dialog.value = true
}


async function dohvatiServise() {
  const odgovor = await fetch(
    API_URL + '/servisi?q=' + pretraga.value +
    '&page=' + page.value +
    '&per_page=' + per_page.value
  )

  const podaci = await odgovor.json()

  servisi.value = podaci.items
  page.value = podaci.page
  pages.value = podaci.pages
}

async function pretraziServise() {
  page.value = 1
  await dohvatiServise()
}
async function dohvatiVozila() {
  const odgovor = await fetch(API_URL + '/vozila?per_page=100')
  const podaci = await odgovor.json()

  vozila.value = []

  for (let i = 0; i < podaci.items.length; i++) {
    vozila.value.push({
      title: podaci.items[i].marka + ' ' + podaci.items[i].model + ' - ' + podaci.items[i].registracija,
      value: podaci.items[i].id
    })
  }
}

async function dohvatiMehanicare() {
  const odgovor = await fetch(API_URL + '/mehanicari-dropdown')
  const podaci = await odgovor.json()

  mehanicari.value = podaci
}

async function spremiServis() {
  if (datum.value == '' || opis.value == '' || cijena.value == '') {
  poruka.value = 'Datum, opis i cijena su obavezni.'
  snackbar.value = true
  return
}

if (cijena.value <= 0) {
  poruka.value = 'Cijena mora biti veća od 0.'
  snackbar.value = true
  return
}
  const servis = {
    datum: datum.value,
    opis: opis.value,
    cijena: cijena.value,
    vozilo_id: vozilo_id.value,
    mehanicar_id: mehanicar_id.value
  }

  if (uredjivanje.value) {
    await fetch(API_URL + '/servisi/' + odabrani_id.value, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(servis)
    })
  } else {
    await fetch(API_URL + '/servisi', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(servis)
    })
  }

  ocistiFormu()
  await dohvatiServise()
  poruka.value = 'Podaci su uspješno spremljeni.'
snackbar.value = true
}

function urediServis(servis) {
  uredjivanje.value = true
  odabrani_id.value = servis.id

  datum.value = servis.datum
  opis.value = servis.opis
  cijena.value = servis.cijena
  vozilo_id.value = servis.vozilo_id
  mehanicar_id.value = servis.mehanicar_id
}

function odustani() {
  ocistiFormu()
}

function ocistiFormu() {
  datum.value = ''
  opis.value = ''
  cijena.value = ''
  vozilo_id.value = null
  mehanicar_id.value = null

  uredjivanje.value = false
  odabrani_id.value = null
}

async function obrisiServis(id) {
  const potvrda = confirm('Jeste li sigurni da želite obrisati servis?')

  if (potvrda) {
    await fetch(API_URL + '/servisi/' + id, {
      method: 'DELETE'
    })

    await dohvatiServise()
    poruka.value = 'Servis je uspješno obrisan.'
snackbar.value = true
  }
}

onMounted(async () => {
  await dohvatiVozila()
  await dohvatiMehanicare()
  await dohvatiServise()
})
</script>