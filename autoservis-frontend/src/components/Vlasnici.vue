<template>
  <v-card class="pa-4">
    <v-card-title>
      Vlasnici
    </v-card-title>
    
    <v-card-text>


      <v-row>
  <v-col cols="12" md="6">
    <v-text-field label="Ime" v-model="ime"></v-text-field>
  </v-col>

  <v-col cols="12" md="6">
    <v-text-field label="Prezime" v-model="prezime"></v-text-field>
  </v-col>

  <v-col cols="12" md="6">
    <v-text-field label="Telefon" v-model="telefon"></v-text-field>
  </v-col>

  <v-col cols="12" md="6">
    <v-text-field label="Email" v-model="email"></v-text-field>
  </v-col>
</v-row>


      
      <v-btn
        color="primary"
        class="mb-5"
        @click="spremiVlasnika"
      >
        {{ uredjivanje ? 'Spremi promjene' : 'Dodaj vlasnika' }}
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
        @keyup="dohvatiVlasnike"
      ></v-text-field>

      <v-table>
        <thead>
        <tr>
          <th>ID</th>
          <th>Ime</th>
          <th>Prezime</th>
          <th>Telefon</th>
          <th>Email</th>
          <th>Akcije</th>
        </tr>
        </thead>

        <tbody>
        <tr
          v-for="vlasnik in vlasnici"
          :key="vlasnik.id"
        >
          <td>{{ vlasnik.id }}</td>
          <td>{{ vlasnik.ime }}</td>
          <td>{{ vlasnik.prezime }}</td>
          <td>{{ vlasnik.telefon }}</td>
          <td>{{ vlasnik.email }}</td>
          <td>

            <v-btn
           color="green"
           size="small"
           class="mr-2"
           @click="prikaziDetalje(vlasnik)"
>
             Detalji
            </v-btn>
            <v-btn
              color="blue"
              size="small"
              class="mr-2"
              @click="urediVlasnika(vlasnik)"
            >
              Uredi
            </v-btn>

            <v-btn
              color="red"
              size="small"
              @click="obrisiVlasnika(vlasnik.id)"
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
    @update:model-value="dohvatiVlasnike"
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
      <p><b>Ime:</b> {{ detalji.ime }}</p>
      <p><b>Prezime:</b> {{ detalji.prezime }}</p>
      <p><b>Telefon:</b> {{ detalji.telefon }}</p>
      <p><b>Email:</b> {{ detalji.email }}</p>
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

const vlasnici = ref([])
const pretraga = ref('')

const ime = ref('')
const prezime = ref('')
const telefon = ref('')
const email = ref('')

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

async function dohvatiVlasnike() {
  const odgovor = await fetch(
    API_URL + '/vlasnici?q=' + pretraga.value +
    '&page=' + page.value +
    '&per_page=' + per_page.value
  )
  async function pretraziVlasnike() {
  page.value = 1
  await dohvatiVlasnike()
}

  const podaci = await odgovor.json()

  vlasnici.value = podaci.items
  page.value = podaci.page
  pages.value = podaci.pages
}



async function spremiVlasnika() {
  if (ime.value == '' || prezime.value == '' || email.value == '') {
    poruka.value = 'Ime, prezime i email su obavezni.'
    snackbar.value = true
    return
  }



  const vlasnik = {
    ime: ime.value,
    prezime: prezime.value,
    telefon: telefon.value,
    email: email.value
  }


  if (uredjivanje.value) {
    await fetch(API_URL + '/vlasnici/' + odabrani_id.value, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(vlasnik)
    })
  } else {
    await fetch(API_URL + '/vlasnici', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(vlasnik)
    })
  }

  ocistiFormu()
  await dohvatiVlasnike()
  poruka.value = 'Podaci su uspješno spremljeni.'
snackbar.value = true
}

function urediVlasnika(vlasnik) {
  uredjivanje.value = true
  odabrani_id.value = vlasnik.id

  ime.value = vlasnik.ime
  prezime.value = vlasnik.prezime
  telefon.value = vlasnik.telefon
  email.value = vlasnik.email
}

function odustani() {
  ocistiFormu()
}

function ocistiFormu() {
  ime.value = ''
  prezime.value = ''
  telefon.value = ''
  email.value = ''

  uredjivanje.value = false
  odabrani_id.value = null
}

async function obrisiVlasnika(id) {
  const potvrda = confirm('Jeste li sigurni da želite obrisati vlasnika?')

  if (potvrda) {
    await fetch(API_URL + '/vlasnici/' + id, {
      method: 'DELETE'
    })

    await dohvatiVlasnike()
    poruka.value = 'Vlasnik je uspješno obrisan.'
snackbar.value = true
  }
}

onMounted(async () => {
  await dohvatiVlasnike()
  

})
</script>