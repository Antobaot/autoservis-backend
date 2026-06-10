<template>
  <v-card class="pa-4">
    <v-card-title>
      Mehaničari
    </v-card-title>

    <v-card-text>
      <v-row>
        <v-col cols="12" md="4">
          <v-text-field label="Ime" v-model="ime"></v-text-field>
        </v-col>

        <v-col cols="12" md="4">
          <v-text-field label="Prezime" v-model="prezime"></v-text-field>
        </v-col>

        <v-col cols="12" md="4">
          <v-text-field label="Telefon" v-model="telefon"></v-text-field>
        </v-col>
      </v-row>

      <v-btn color="primary" class="mb-5" @click="spremiMehanicara">
        {{ uredjivanje ? 'Spremi promjene' : 'Dodaj mehaničara' }}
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
        @keyup="dohvatiMehanicare"
      ></v-text-field>

      <v-table>
        <thead>
        <tr>
          <th>ID</th>
          <th>Ime</th>
          <th>Prezime</th>
          <th>Telefon</th>
          <th>Akcije</th>
        </tr>
        </thead>

        <tbody>
        <tr
          v-for="mehanicar in mehanicari"
          :key="mehanicar.id"
        >
          <td>{{ mehanicar.id }}</td>
          <td>{{ mehanicar.ime }}</td>
          <td>{{ mehanicar.prezime }}</td>
          <td>{{ mehanicar.telefon }}</td>
          <td>
            <v-btn
              color="green"
              size="small"
              class="mr-2"
              @click="prikaziDetalje(mehanicar)"
            >
              Detalji
            </v-btn>

            <v-btn
              color="blue"
              size="small"
              class="mr-2"
              @click="urediMehanicara(mehanicar)"
            >
              Uredi
            </v-btn>

            <v-btn
              color="red"
              size="small"
              @click="obrisiMehanicara(mehanicar.id)"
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
    @update:model-value="dohvatiMehanicare"
  ></v-pagination>
</div>
    </v-card-text>

    <v-dialog v-model="dialog" max-width="500">
      <v-card>
        <v-card-title>
          Detalji mehaničara
        </v-card-title>

        <v-card-text>
          <p><b>ID:</b> {{ detalji.id }}</p>
          <p><b>Ime:</b> {{ detalji.ime }}</p>
          <p><b>Prezime:</b> {{ detalji.prezime }}</p>
          <p><b>Telefon:</b> {{ detalji.telefon }}</p>
        </v-card-text>

        <v-card-actions>
          <v-spacer></v-spacer>

          <v-btn color="primary" @click="dialog = false">
            Zatvori
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>

    <v-snackbar
      v-model="snackbar"
      timeout="3000"
    >
      {{ poruka }}
    </v-snackbar>
  </v-card>
</template>

<script setup>
import { ref, onMounted } from 'vue'
const page = ref(1)
const pages = ref(1)
const per_page = ref(5)

const API_URL = 'http://127.0.0.1:5000'

const mehanicari = ref([])
const pretraga = ref('')

const ime = ref('')
const prezime = ref('')
const telefon = ref('')

const uredjivanje = ref(false)
const odabrani_id = ref(null)

const snackbar = ref(false)
const poruka = ref('')

const dialog = ref(false)
const detalji = ref({})

function prikaziDetalje(mehanicar) {
  detalji.value = mehanicar
  dialog.value = true
}

async function dohvatiMehanicare() {
  const odgovor = await fetch(
    API_URL + '/mehanicari?q=' + pretraga.value +
    '&page=' + page.value +
    '&per_page=' + per_page.value
  )
  async function pretraziMehanicare() {
  page.value = 1
  await dohvatiMehanicare()
}

  const podaci = await odgovor.json()

  mehanicari.value = podaci.items
  page.value = podaci.page
  pages.value = podaci.pages
}

async function spremiMehanicara() {

  if (ime.value == '' || prezime.value == '') {
  poruka.value = 'Ime i prezime su obavezni.'
  snackbar.value = true
  return
}
  const mehanicar = {
    ime: ime.value,
    prezime: prezime.value,
    telefon: telefon.value
  }

  if (uredjivanje.value) {
    await fetch(API_URL + '/mehanicari/' + odabrani_id.value, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(mehanicar)
    })
  } else {
    await fetch(API_URL + '/mehanicari', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(mehanicar)
    })
  }

  ocistiFormu()
  await dohvatiMehanicare()

  poruka.value = 'Podaci su uspješno spremljeni.'
  snackbar.value = true
}

function urediMehanicara(mehanicar) {
  uredjivanje.value = true
  odabrani_id.value = mehanicar.id

  ime.value = mehanicar.ime
  prezime.value = mehanicar.prezime
  telefon.value = mehanicar.telefon
}

function odustani() {
  ocistiFormu()
}

function ocistiFormu() {
  ime.value = ''
  prezime.value = ''
  telefon.value = ''

  uredjivanje.value = false
  odabrani_id.value = null
}

async function obrisiMehanicara(id) {
  const potvrda = confirm('Jeste li sigurni da želite obrisati mehaničara?')

  if (potvrda) {
    await fetch(API_URL + '/mehanicari/' + id, {
      method: 'DELETE'
    })

    await dohvatiMehanicare()

    poruka.value = 'Mehaničar je uspješno obrisan.'
    snackbar.value = true
  }
}

onMounted(async () => {
  await dohvatiMehanicare()
})
</script>