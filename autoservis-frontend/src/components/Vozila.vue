<template>
  <v-card class="pa-4">
    <v-card-title>Vozila</v-card-title>

    <v-card-text>
      <v-row>
  <v-col cols="12" md="6">
    <v-text-field
      label="Marka"
      v-model="marka"
    ></v-text-field>
  </v-col>

  <v-col cols="12" md="6">
    <v-text-field
      label="Model"
      v-model="model"
    ></v-text-field>
  </v-col>

  <v-col cols="12" md="4">
    <v-text-field
      label="Godina"
      v-model="godina"
      type="number"
    ></v-text-field>
  </v-col>

  <v-col cols="12" md="4">
    <v-text-field
      label="Registracija"
      v-model="registracija"
    ></v-text-field>
  </v-col>

  <v-col cols="12" md="4">
    <v-select
      label="Vlasnik"
      v-model="vlasnik_id"
      :items="vlasnici"
    ></v-select>
  </v-col>
</v-row>

      <v-btn color="primary" class="mb-5" @click="spremiVozilo">
        {{ uredjivanje ? 'Spremi promjene' : 'Dodaj vozilo' }}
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
  @keyup="pretraziVozila"
></v-text-field>

      <v-table>
        <thead>
        <tr>
          <th>ID</th>
          <th>Marka</th>
          <th>Model</th>
          <th>Godina</th>
          <th>Registracija</th>
          <th>Vlasnik</th>
          <th>Akcije</th>
        </tr>
        </thead>

        <tbody>
        <tr v-for="vozilo in vozila" :key="vozilo.id">
          <td>{{ vozilo.id }}</td>
          <td>{{ vozilo.marka }}</td>
          <td>{{ vozilo.model }}</td>
          <td>{{ vozilo.godina }}</td>
          <td>{{ vozilo.registracija }}</td>
          <td>{{ vozilo.vlasnik_puno_ime }}</td>
          <td>

            <v-btn
            color="green"
            size="small"
             class="mr-2"
            @click="prikaziDetalje(vozilo)"
>
            Detalji
            </v-btn>
            <v-btn
              color="blue"
              size="small"
              class="mr-2"
              @click="urediVozilo(vozilo)"
            >
              Uredi
            </v-btn>

            <v-btn
              color="red"
              size="small"
              @click="obrisiVozilo(vozilo.id)"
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
    @update:model-value="dohvatiVozila"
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
      Detalji vlasnika
    </v-card-title>

    <v-card-text>
      <p><b>ID:</b> {{ detalji.id }}</p>
      <p><b>Marka:</b> {{ detalji.marka }}</p>
      <p><b>Model:</b> {{ detalji.model }}</p>
      <p><b>Godina:</b> {{ detalji.godina }}</p>
      <p><b>Registracija:</b> {{ detalji.registracija }}</p>
      <p><b>Vlasnik:</b> {{ detalji.vlasnik_puno_ime }}</p>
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

const API_URL = 'http://127.0.0.1:5000'

const vozila = ref([])
const vlasnici = ref([])
const pretraga = ref('')
const page = ref(1)
const pages = ref(1)
const per_page = ref(5)

const marka = ref('')
const model = ref('')
const godina = ref('')
const registracija = ref('')
const vlasnik_id = ref(null)

const uredjivanje = ref(false)
const odabrani_id = ref(null)
const snackbar = ref(false)
const poruka = ref('')
const dialog = ref(false)
const detalji = ref({})
function prikaziDetalje(vlasnik) {
  detalji.value = vlasnik
  dialog.value = true
}

async function pretraziVozila() {
  page.value = 1
  await dohvatiVozila()
}

async function dohvatiVozila() {
  const odgovor = await fetch(
    API_URL + '/vozila?q=' + pretraga.value +
    '&page=' + page.value +
    '&per_page=' + per_page.value
  )

  const podaci = await odgovor.json()

  vozila.value = podaci.items
  page.value = podaci.page
  pages.value = podaci.pages
}

async function dohvatiVlasnike() {
  const odgovor = await fetch(API_URL + '/vlasnici-dropdown')
  const podaci = await odgovor.json()

  vlasnici.value = podaci
}




async function spremiVozilo() {
  if (marka.value == '' || model.value == '' || registracija.value == '') {
  poruka.value = 'Marka, model i registracija su obavezni.'
  snackbar.value = true
  return
}
  const vozilo = {
    marka: marka.value,
    model: model.value,
    godina: godina.value,
    registracija: registracija.value,
    vlasnik_id: vlasnik_id.value
  }

  if (uredjivanje.value) {
    await fetch(API_URL + '/vozila/' + odabrani_id.value, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(vozilo)
    })
  } else {
    await fetch(API_URL + '/vozila', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(vozilo)
    })
  }

  ocistiFormu()
  await dohvatiVozila()
  poruka.value = 'Podaci su uspješno spremljeni.'
snackbar.value = true
}

function urediVozilo(vozilo) {
  uredjivanje.value = true
  odabrani_id.value = vozilo.id

  marka.value = vozilo.marka
  model.value = vozilo.model
  godina.value = vozilo.godina
  registracija.value = vozilo.registracija
  vlasnik_id.value = vozilo.vlasnik_id
}

function odustani() {
  ocistiFormu()
}

function ocistiFormu() {
  marka.value = ''
  model.value = ''
  godina.value = ''
  registracija.value = ''
  vlasnik_id.value = null

  uredjivanje.value = false
  odabrani_id.value = null
}

async function obrisiVozilo(id) {
  const potvrda = confirm('Jeste li sigurni da želite obrisati vozilo?')

  if (potvrda) {
    await fetch(API_URL + '/vozila/' + id, {
      method: 'DELETE'
    })

    await dohvatiVozila()
    poruka.value = 'Vozilo je uspješno obrisano.'
snackbar.value = true
  }

}

onMounted(async () => {
  await dohvatiVlasnike()
  await dohvatiVozila()
})
</script>